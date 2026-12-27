"""El cuaderno C5.11: por qué los sueños largos se estropean, y por qué el mejor plan imaginado casi nunca es el mejor. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from comun4 import TACTO
from comun5 import CRISTAL, MANOS, PRACTICA, PPO, SAC
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno
from p511 import EXTRA as DE_LA_PRACTICA

EXTRA = '''
AZAR = np.random.default_rng(511)
''' + DE_LA_PRACTICA.replace('print("Taller listo. SAC, el de P5.7, ya está montado.")', '''
def practicar_al_azar(semilla, intentos=128):
    """Intentos moviéndose al azar. Devuelve la memoria."""
    manos, memoria = Manos(32, semilla), Memoria()
    for tanda in range(intentos // 32):
        manos.empezar(range(32))
        for paso in range(DECISIONES):
            estado, accion = manos.estado(), manos.azar.uniform(-1, 1, (32, 2)).astype(np.float32)
            memoria.guardar(estado, accion, manos.mover(accion), manos.estado())
    return memoria

print("Taller listo.")''')

C = [md(r'''
# C5.11 · Sueños cortos

**Etapa 5, mueve cosas. Cuaderno de ciencia.** Acompaña a P5.11, y cierra la etapa.

## Qué vas a entender hoy

En P5.11 la mano imaginaba **un** paso, y volvía a la realidad. Parece poca cosa. Si sabe imaginar un paso, ¿por qué no imagina veinticinco, prueba mil planes en la cabeza y hace el mejor?

Porque salen mal, por dos motivos:

1. Los errores **se encadenan**: cada paso imaginado se apoya en el anterior, que ya estaba un poco mal.
2. El plan que mejor pinta suele ser el que **más se equivoca**. Esto es más raro, y vale para mucho más que los robots.

Hay cuatro «✏ Tu turno». Calcula hora y media; el final del apartado 3 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué es un modelo del mundo?", "Una red que contesta «¿qué pasará si hago esto?» (P5.11)."),
    ("¿Cuánto suman infinitos sumandos, cada uno el anterior por 0,81?", "El primero entre 1 − 0,81 (C5.10)."),
    ("¿Qué es la duda?", "Lo que se desvían entre sí varios modelos del mundo (P5.11)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + TACTO + CORRECTOR + CRISTAL + MANOS + PRACTICA + PPO + SAC + EXTRA, True), md(r'''
## 2. Errores que crían

Cierra los ojos y camina por tu pasillo. El primer paso, bien. El segundo lo das desde donde **crees** que estás. Te has torcido un poco, y el tercero parte de ahí. Al décimo estás contra la pared.

Pongámosle números. En cada paso pasan dos cosas:

- el error que ya traías se multiplica por un número, el **contagio**;
- y se añade el fallo nuevo de ese paso.

$$\text{error nuevo} = \text{contagio} \cdot \text{error} + \text{fallo}$$
'''), *turno('''
Escribe el error después de un paso más. Tienes `contagio`, `error` y `fallo`.
''', '''def un_paso_mas(error, contagio, fallo):
    return ...

comprueba(limpio(respuesta_de(un_paso_mas, 2.0, 1.5, 0.5)), 3.5)
listo_1 = hecho(un_paso_mas, 2.0, 1.5, 0.5)
if listo_1:
    plt.figure(figsize=(7, 3))
    for contagio, color in [(0.8, VERDE), (1.0, AZUL), (1.2, ROJO)]:
        errores = [0.0]
        for paso in range(25):
            errores.append(un_paso_mas(errores[-1], contagio, 0.5))
        plt.plot(errores, color=color, linewidth=2, label=f"contagio {con_coma(contagio)}")
        print(f"Contagio {con_coma(contagio)}: tras 5 pasos, {con_coma(errores[5])} mm; tras 25, {con_coma(errores[25])}")
    plt.ylim(0, 30)
    plt.xlabel("pasos con los ojos cerrados")
    plt.ylabel("error (mm)")
    plt.legend()
    plt.show()''', [
    '''    return contagio * error + fallo'''],
    "`contagio * error + fallo`.",
    "El fallo de cada paso es el **mismo** en los tres: medio milímetro. Con contagio menor que 1 los errores viejos se van olvidando, y nunca pasan de 2,5: es la suma de C5.10. Con 1 se van sumando. Con más de 1, el error se multiplica solo, y a los 25 pasos es casi quinientas veces el de uno.",
    titulo="El contagio"), md('''
¿De qué depende el contagio? No de la red. Del **mundo**. Una bola que rueda dentro de un cuenco vuelve siempre al fondo: contagio menor que 1. Un lápiz de pie sobre la punta: un pelo de diferencia y cae para el otro lado. Contagio mucho mayor que 1.

Y el cubo es de los malos. Si crees que el dedo está medio milímetro más a la derecha de lo que está, crees que lo empujas por una esquina y no por la otra, y gira al revés.
'''), md('''
## 3. Soñar con el cubo

Vamos a verlo con las adivinas de P5.11. Practican 128 intentos de verdad. Luego les damos el **principio** de un intento nuevo y las 25 decisiones, y que se imaginen el intento entero, paso sobre paso, sin mirar. Lo comparamos con lo que pasó.
'''), *turno('''
En cada paso, `dice` es lo que se mueve el cubo según la adivina. Apunta dónde está ahora el cubo **imaginado**: donde estaba en la imaginación, más lo que dice. (Es la línea que encadena: el paso siguiente saldrá de aquí.)
''', '''def cubo_imaginado(cubo, dice):
    return ...

comprueba(limpio(respuesta_de(cubo_imaginado, 10.0, -2.5)), 7.5)
listo_2 = listo_1 and hecho(cubo_imaginado, 10.0, -2.5)

def sonar(adivinas, estado, acciones, mira_cada=99):
    """Imagina el intento entero desde ese estado. Devuelve, paso a paso, dónde cree cada adivina que está el cubo. Cada `mira_cada` pasos abre los ojos."""
    suenos = []
    for cual in range(3):
        yema, cubo, meta = desmontar(estado[0])
        camino = [cubo]
        for paso in range(len(acciones)):
            if paso and paso % mira_cada == 0:
                yema, cubo, _ = desmontar(estado[paso])
            dice = adivinas.dicen(montar(yema, cubo, meta), acciones[paso])[cual]
            yema, cubo = (yema + PASO * acciones[paso]).clamp(-CAMPO, CAMPO), cubo_imaginado(cubo, dice)
            camino.append(cubo)
        suenos.append(torch.stack(camino))
    return torch.stack(suenos)                                   # adivinas x pasos x intentos x 2

if listo_2:
    torch.manual_seed(511)
    adivinas = Adivinas()
    adivinas.estudiar(practicar_al_azar(511), 1500)
    nuevo = practicar_al_azar(512)
    estados, acciones = nuevo.tablas[0][:nuevo.guardados].reshape(4, DECISIONES, 32, 6), nuevo.tablas[1][:nuevo.guardados].reshape(4, DECISIONES, 32, 2)
    estados, acciones = estados.transpose(0, 1).flatten(1, 2), acciones.transpose(0, 1).flatten(1, 2)        # pasos x 128 intentos
    de_verdad = desmontar(estados.reshape(-1, 6))[1].reshape(DECISIONES, 128, 2)
    movidos = (de_verdad[-1] - de_verdad[0]).norm(dim=1) > 5                                                 # solo donde el cubo se movió
    plt.figure(figsize=(7, 3.2))
    for cada, nombre, color in [(99, "de un tirón", ROJO), (5, "mirando cada 5 pasos", AZUL), (1, "mirando en cada paso", VERDE)]:
        sueno = sonar(adivinas, estados, acciones, cada)[:, :DECISIONES]
        error = (sueno - de_verdad).norm(dim=3)[:, :, movidos].mean(dim=(0, 2)).numpy()
        plt.plot(error, color=color, linewidth=2, label=nombre)
        print(f"{nombre:<22} error al final del intento: {con_coma(error[-1])} mm")
    quieto = (de_verdad - de_verdad[0]).norm(dim=2)[:, movidos].mean(dim=1).numpy()
    plt.plot(quieto, "--", color=GRIS, label="decir que el cubo no se mueve")
    print(f"{'decir que no se mueve':<22} error al final del intento: {con_coma(quieto[-1])} mm")
    plt.xlabel("pasos imaginados")
    plt.ylabel("a cuánto está del cubo (mm)")
    plt.legend(fontsize=8)
    plt.show()''', [
    '''    return cubo + dice'''],
    "`cubo + dice`.",
    "Mira la línea roja y la de puntos: van juntas. Soñar el intento entero, de un tirón, acierta lo mismo que no soñar nada y decir «el cubo no se moverá». Y es la misma red que, mirando en cada paso, falla milímetro y medio. La azul hace dientes de sierra: cada vez que abre los ojos el error cae a casi nada, y vuelve a crecer.",
    titulo="Encadenar"), md('''
> **Para recordar:** imaginar un paso desde mil sitios reales es mucho más fiable que imaginar mil pasos desde un sitio.

Eso es justo lo que hacía P5.11: cada ensayo salía de un recuerdo **de verdad**. La idea es de Richard Sutton, de 1990, y se llama **Dyna**.

**Buen sitio para parar.**
'''), md('''
## 4. El plan que mejor pinta

Segundo problema. Supón que imaginas mil planes y eliges el mejor. ¿Qué puede salir mal, si cada nota imaginada se equivoca solo un poco, y unas veces de más y otras de menos?

Haz la cuenta en el peor caso posible: mil planes que en realidad valen **lo mismo**, cero.
'''), *turno('''
Elige el plan con mejor nota imaginada, `np.argmax(imaginado)`, y devuelve su número.
''', '''def el_que_mejor_pinta(imaginado):
    return ...

comprueba(int(respuesta_de(el_que_mejor_pinta, np.array([0.1, 2.0, 1.0]))) if hecho(el_que_mejor_pinta, np.array([0.1, 2.0, 1.0])) else Ellipsis, 1)
listo_3 = listo_2 and hecho(el_que_mejor_pinta, np.array([0.1, 2.0, 1.0]))
if listo_3:
    print("planes   lo que promete   lo que da")
    for planes in [1, 10, 100, 1000]:
        promete, da = [], []
        for vez in range(500):
            de_verdad_vale = np.zeros(planes)
            imaginado = de_verdad_vale + AZAR.normal(0, 1, planes)        # el modelo se equivoca en 1, arriba o abajo
            elegido = el_que_mejor_pinta(imaginado)
            promete.append(imaginado[elegido])
            da.append(de_verdad_vale[elegido])
        print(f"{planes:>6} {con_coma(np.mean(promete)):>14} {con_coma(np.mean(da)):>11}")''', [
    '''    return np.argmax(imaginado)'''],
    "`np.argmax(imaginado)`.",
    "Cuantos más planes miras, **más promete** el elegido y lo mismo da. No has encontrado el mejor plan: has encontrado el error más grande a tu favor. El modelo no miente a propósito. Eres tú, que al elegir el máximo vas a buscar justo donde se equivoca.",
    titulo="Mil planes iguales"), md('''
Se llama la **maldición del ganador**, y la descubrieron unos ingenieros de petróleo en 1971. En una subasta, cada empresa calcula cuánto petróleo hay en un terreno. Unas se pasan y otras se quedan cortas. ¿Quién gana la subasta? La que **más** se ha pasado. Ganar era una mala noticia.

Lo verás por todas partes: el fichaje de la temporada que luego decepciona, la oferta más barata de una obra, la receta que ganó entre cien probadas con una sola semilla. Por eso en P5.8 la elegías con unas semillas y la examinabas con otras.
'''), md('''
## 5. Desconfiar

¿Hay remedio? Sí, y ya tienes la pieza: la **duda**. Unos planes van por terreno conocido, y su nota es fiable. Otros van por donde nunca has pisado. Si dos prometen lo mismo, mejor el conocido.

La receta: a cada nota se le resta algo por lo que se duda de ella.
'''), *turno('''
Escribe la nota prudente: lo imaginado, menos `miedo` por la `duda`.
''', '''def nota_prudente(imaginado, duda, miedo):
    return ...

comprueba(limpio(respuesta_de(nota_prudente, 5.0, 1.5, 2.0)), 2.0)
listo_4 = listo_3 and hecho(nota_prudente, 5.0, 1.5, 2.0)
if listo_4:
    miedos = np.arange(0, 6.1, 0.5)
    da = np.zeros((2000, len(miedos)))
    for vez in range(2000):
        vale = AZAR.normal(0, 1, 200)                                    # esta vez unos planes son mejores que otros
        dudas = AZAR.choice([0.2, 3.0], 200)                             # la mitad, por terreno conocido; la otra mitad, no
        imaginado = vale + AZAR.normal(0, 1, 200) * dudas
        for puesto, miedo in enumerate(miedos):
            da[vez, puesto] = vale[el_que_mejor_pinta(nota_prudente(imaginado, dudas, miedo))]
    plt.figure(figsize=(7, 3))
    plt.plot(miedos, da.mean(axis=0), "o-", color=VERDE, linewidth=2)
    plt.axhline(2.5, linestyle="--", color=GRIS, label="el mejor de los conocidos, más o menos")
    plt.xlabel("miedo")
    plt.ylabel("lo que da de verdad el plan elegido")
    plt.legend(fontsize=8)
    plt.show()
    print("Sin miedo da", con_coma(da.mean(axis=0)[0]), "; con miedo 1,", con_coma(da.mean(axis=0)[2]), "; con miedo 3,", con_coma(da.mean(axis=0)[6]))''', [
    '''    return imaginado - miedo * duda'''],
    "`imaginado - miedo * duda`.",
    "Sin miedo elige casi siempre un plan de los desconocidos, porque son los que más se pasan al prometer, y luego dan 0,8. Con miedo 3 se queda con los que conoce, y da el triple. Aquí el miedo no cansa, porque hay cien planes conocidos y alguno es bueno. Si solo hubiera dos, una mano muy miedosa no haría nunca nada nuevo.",
    titulo="La nota prudente"), md('''
El `me_fio` de P5.11 es la versión más sencilla de esto: miedo infinito a partir de 1 milímetro de duda, y ninguno por debajo.

¿Y la curiosidad? Es **el signo contrario**. En P5.9 la mano iba adonde más dudaba. La misma cuenta, con un más: sirve para aprender. Con un menos, para no meter la pata. Un buen robot hace lo primero en el taller y lo segundo delante de un cliente.
'''), md('''
## 6. Lo que pasó al intentarlo con la mano

Preparando P5.11 probé primero lo que parecía más listo: ninguna red que decida, solo las adivinas. En cada paso, imaginar cientos de planes y hacer el mejor. Con 1.200 intentos de verdad para aprender, el cubo llegaba a su meta **de 35 a 60 veces de cada 100**, y de ahí no pasaba. Imaginar más pasos por delante no lo mejoraba. Y hacer «el mejor plan» salía peor que hacer la **media** de los mejores: la maldición, en directo.

Lo que funcionó fue lo modesto: sueños de un paso, mezclados a medias con recuerdos de verdad, para enseñar a la red que decide. Con 320 intentos, unos 165 aciertos de 200.

Hay robots que llegan más lejos soñando. En 2022, un perro robot aprendió a andar **en una hora** de práctica real, desde cero, soñando el resto. En el mismo trabajo, dos brazos aprendieron a coger piezas **mirando con una cámara**. Sus modelos son mucho mayores que estos y no imaginan milímetros: imaginan lo que notarán sus sensores, resumido en una lista de números que la red se inventa. Es la misma idea que la tuya, con un ojo dentro.
'''), md('''
## 7. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Examinar el modelo a un paso, y usarlo a veinte | Parecía buenísimo | Examínalo a los pasos a los que lo vas a usar |
| Creerse la nota imaginada del plan elegido | Promete mucho más de lo que da | Solo cuenta la nota de verdad |
| Practicar solo con sueños | Aprende un mundo que no existe | Mezclados siempre con recuerdos reales |
| Un modelo entrenado con otra mano, u otro cubo | Falla sin avisar | Las adivinas estudian siempre lo último |

## 8. Qué está simplificado

- **El contagio no es un número fijo.** Cambia de un sitio a otro: con el dedo lejos del cubo es casi cero, y en una esquina, enorme.
- **La duda también se equivoca.** Tres adivinas pueden estar de acuerdo y equivocadas las tres, sobre todo si han visto lo mismo.
- **En el apartado 5** los planes tienen dos dudas posibles y las sabemos exactas. En la vida real, la duda es otra cosa que hay que adivinar.
'''), md('''
## 9. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G son los de siempre; la mesa y las muchas manos son las de P5.4.

| Orden | Qué hace |
|---|---|
| `sonar(adivinas, estado, acciones, mira_cada)` | Encadena pasos imaginados, y abre los ojos cada tantos |
| `tabla.reshape(4, DECISIONES, 32, 6)` | Reordena los recuerdos: tandas, pasos, manos y números |
| `.transpose(0, 1).flatten(1, 2)` | Pone los pasos delante, y junta tandas y manos en una sola lista de intentos |
| `AZAR.choice([0.2, 3.0], 200)` | Doscientas veces, una de las dos, a suertes |
'''), md('''
## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Error acumulado | El de un camino imaginado, que crece porque cada paso sale del anterior |
| Horizonte | Cuántos pasos por delante se imagina |
| Maldición del ganador | Lo elegido por tener la mejor nota suele ser peor de lo que decía su nota |
| Dyna | Aprender a la vez de recuerdos reales y de pasos imaginados |

**Fin de la etapa 5.** La mano sabe empujar un cubo a donde le digas, y casi todo lo ha descubierto sola. En la **etapa 6** ya no habrá cristal que sujete el objeto: lo tendrá en la palma, con los cuatro dedos, y si se descuida, se le caerá.
''')]
