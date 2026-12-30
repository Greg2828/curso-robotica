"""El cuaderno P7.7: una maestra que lo sabe todo enseña a una alumna que solo ve y toca. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from comun4 import TACTO
from comun7 import COGER, COGIDAS, MESAS, MUNECA
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
from torch import nn

# --- Nueve cilindros, de 30 a 70 mm. Y un ojo de profundidad pequeño, de 64 x 48 píxeles ---
CILINDROS = [30, 35, 40, 45, 50, 55, 60, 65, 70]
montar_mesa([(diametro / 2, 140, [0.05, 0.15, 1, 1]) for diametro in CILINDROS])
MIRILLA = mujoco.Renderer(modelo, 48, 64)
MIRILLA.enable_depth_rendering()
MIRADAS = 24                                                 # un viaje son 24 miradas, una cada 12 centésimas de segundo

def lo_que_ve(mesas, azar):
    """Una foto de distancias por mesa. Se guardan entre -1 (pegado al ojo) y 1 (a 70 centímetros o más)."""
    fotos = np.empty((len(mesas.fisica), 1, 48, 64), np.float32)
    for n, estado in enumerate(mesas.fisica):
        mujoco.mj_setState(modelo, datos, estado, FOTO_FIJA)
        mujoco.mj_forward(modelo, datos)
        MIRILLA.update_scene(datos, "ojo")
        fotos[n, 0] = np.clip(1000 * MIRILLA.render() + azar.normal(0, 1, (48, 64)), 0, 700) / 350 - 1
    return fotos

def viajar(conduce, cuantos, semilla, corrige=None, empujon=0, ojo=True, piel=True):
    """Tantos viajes a la vez: acercarse, cerrar y levantar. En cada mirada, `conduce` da cinco órdenes. Si hay `corrige`, se apunta lo que habría hecho ella.
    `empujon`: milímetros que alguien corre el cilindro, como mucho, a mitad de camino. Devuelve si lo ha cogido, las lecciones y las mesas."""
    azar = np.random.default_rng(semilla)
    cuales = azar.integers(0, 9, cuantos)
    mesas = mesa_con(cuales, semilla, baile=35)
    mesas.mover([-150, 0, 85, 0, 0, 0], segundos=0.2)
    cuando, corre = azar.integers(2, 8, cuantos), azar.uniform(-1, 1, (cuantos, 2)) * empujon / 1000
    cierre, alto, yemas, tamano, veces, fotos_, pieles_, ordenes_ = np.zeros(cuantos), np.full(cuantos, 85.0), np.zeros((cuantos, 4)), np.zeros(cuantos), np.zeros(cuantos), [], [], []
    for mirada in range(MIRADAS):
        for mano in np.flatnonzero((cuando == mirada) & (cierre < 0.05)):
            sitio = 1 + DONDE_VASO[cuales[mano]]
            mesas.fisica[mano, sitio:sitio + 2] += corre[mano]
        ve = lo_que_ve(mesas, azar) if conduce is not maestra or corrige is not None else None
        nota = np.column_stack([np.clip(yemas / 5, 0, 2), cierre]).astype(np.float32)               # lo que notan las cuatro yemas, y cuánto ha cerrado ya
        manda = conduce(mesas, cuales, yemas, cierre, ve if ojo or ve is None else np.ones_like(ve), nota if piel else nota * [0, 0, 0, 0, 1])
        if corrige is not None:
            fotos_.append(ve)
            pieles_.append(nota)
            ordenes_.append(corrige(mesas, cuales, yemas, cierre, None, None))
        abierta = cierre < 0.05
        tamano, veces = np.where(abierta, tamano + manda[:, 2], tamano), np.where(abierta, veces + 1, veces)
        cierra = (manda[:, 3] > 0.5) | ~abierta
        cierre = np.clip(cierre + 0.25 * cierra, 0, 1)
        alto = np.minimum(205, alto + 20 * ((manda[:, 4] > 0.5) & (cierre > 0.95)))
        va = mesas.muneca.copy()
        va[:, :2] += 20 * np.clip(manda[:, :2], -1, 1) * ~cierra[:, None]
        va[:, 2] = alto
        cerrada = np.array([postura_para(50 + 20 * t / v)[:16] for t, v in zip(tamano, veces)])
        mesas.mover(va, np.clip(ABIERTA + (cerrada - ABIERTA) * cierre[:, None], *LIMITES.T), segundos=0.12)
        yemas = mesas.piel[:, -10:].mean(axis=1)
    mesas.mover(segundos=0.4)
    donde, inclinado = el_suyo(mesas, cuales)
    lecciones = [np.concatenate(cosas) for cosas in (fotos_, pieles_, ordenes_)] if corrige is not None else None
    return (donde[:, 2] - 70 > 60) & (inclinado < 10), lecciones, mesas

class Alumna(nn.Module):
    """Un ojo (convoluciones, como en P3.8) y una piel, que se juntan. Salen cinco órdenes."""
    def __init__(self):
        super().__init__()
        torch.manual_seed(0)
        self.ojo = nn.Sequential(nn.Conv2d(1, 16, 5, 2, 2), nn.ReLU(), nn.Conv2d(16, 24, 3, 2, 1), nn.ReLU(), nn.Conv2d(24, 32, 3, 2, 1), nn.ReLU(), nn.Flatten(), nn.Linear(32 * 6 * 8, 64), nn.ReLU())
        self.junta = nn.Sequential(nn.Linear(64 + 5, 64), nn.ReLU(), nn.Linear(64, 5))

    def forward(self, ve, nota):
        return self.junta(torch.cat([self.ojo(ve), nota], dim=1))

    def __call__(self, *cosas):
        if len(cosas) == 2:
            return super().__call__(*cosas)
        with torch.no_grad():                                # al conducir le pasan también dónde está todo, y no lo mira: solo usa la foto y la piel
            return super().__call__(torch.tensor(np.asarray(cosas[4], np.float32)), torch.tensor(np.asarray(cosas[5], np.float32))).numpy()

print("Taller listo.")
'''

P = [md(r'''
# P7.7 · La maestra y la alumna

**Etapa 7, coge y deja. Cuaderno de práctica.** Va después de C7.6.

## Qué vas a hacer hoy

En esta etapa la mano ha aprendido a coger cilindros. Pero siempre le hemos chivado algo: el sitio, el tamaño. En una fábrica nadie le va a chivar nada. Tiene que apañarse con lo que **ve** y lo que **toca**.

¿Que aprenda desde cero mirando? Se puede, y son días de ordenador. Hay un atajo, y es lo que hacen casi todas las manos robóticas que has visto en vídeos:

1. Una **maestra** que lo sabe todo. Vive en el simulador, y ahí se puede hacer trampa.
2. Una **alumna** que solo ve y toca, y que aprende copiándola.
3. Descubrirás que mirar cómo lo hace otra **no basta**.
4. Y le darás el volante a la alumna, con la maestra al lado.

Hay cuatro «✏ Tu turno». Calcula dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué postura usa la mano para un cilindro de 40 mm, si solo practicó con 30, 50 y 70?", "Una mezcla de la de 30 y la de 50 (P7.2)."),
    ("Una red convolucional, ¿para qué es buena?", "Para leer imágenes: busca formas por zonas (P3.8)."),
    ("¿De dónde salían las respuestas en P7.6?", "De la propia mano, que sabía dónde había dejado la pieza."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + HECHO + RECTAS + ANTORCHA + TACTO + CORRECTOR + MUNECA + MESAS + COGER + COGIDAS + EXTRA, True), md('''
## 2. La maestra

La maestra sabe dónde está el cilindro, al milímetro, y cuánto mide. En cada mirada da cinco órdenes: avanzar, ir de lado, qué tamaño espera, si cerrar ya, y si subir.

Para acercarse mira cuánto le **falta**. Si falta mucho, no puede ir de un salto: como mucho, 20 milímetros por mirada.
'''), *turno('''
Recorta lo que falta entre -20 y 20: `np.clip(falta, -20, 20)`.
''', '''def cuanto_avanza(falta):
    return ...

prueba = np.array([70.0, 5.0, -33.0])
comprueba(numeros(respuesta_de(cuanto_avanza, prueba)) if hecho(cuanto_avanza, prueba) else Ellipsis, [20.0, 5.0, -20.0])
listo_1 = hecho(cuanto_avanza, prueba)

CERCA = 8
def maestra(mesas, cuales, yemas, cierre, ve, nota):
    """Cinco órdenes por mano, sabiéndolo todo. Las dos primeras, en trozos de 20 mm; el tamaño, en trozos de 20 mm desde 50."""
    donde, _ = el_suyo(mesas, cuales)
    mide = np.array(CILINDROS, float)[cuales]
    falta_x = donde[:, 0] + 25 - mide / 2 - np.array([postura_para(m)[16] for m in mide]) - mesas.muneca[:, 0]
    falta_y = donde[:, 1] - mesas.muneca[:, 1]
    llega = (np.abs(falta_x) < CERCA) & (np.abs(falta_y) < CERCA) | (cierre > 0.05)     # a menos de 8 mm, cierra
    falta_x = np.where(np.abs(falta_y) > 10, falta_x - 50, falta_x)                    # si está descentrada, primero se centra, y desde lejos
    sube = (cierre > 0.95) & (yemas.max(axis=1) > 1)                                   # solo sube cuando nota que lo tiene
    return np.column_stack([cuanto_avanza(falta_x) / 20 * ~llega, cuanto_avanza(falta_y) / 20 * ~llega, (mide - 50) / 20, llega, sube]).astype(np.float32)

EMPUJON = 70
if listo_1:
    bien, _, mesas = viajar(maestra, 96, 770)
    bien_empujada, _, _ = viajar(maestra, 96, 770, empujon=EMPUJON)
    print(f"La maestra coge {round(100 * bien.mean())} de cada 100. Si a mitad de camino alguien le mueve el cilindro, {round(100 * bien_empujada.mean())}")''', [
    '''    return np.clip(falta, -20, 20)'''],
    "`np.clip(falta, -20, 20)`.",
    "Sabiéndolo todo, no falla ni una. Y si a mitad de camino le mueven el cilindro hasta 7 centímetros, casi siempre rectifica. Ojo a una línea de su código: cierra cuando está a menos de **8 milímetros**. ¿Por qué no a menos de 1, si lo sabe todo? Porque quien tiene que copiarla no lo sabe todo. Volveremos a esto en el apartado 5.",
    titulo="Paso a paso"), md('''
## 3. La alumna copia

La alumna no sabe dónde está nada. Le llega una foto de distancias, pequeña, y lo que notan sus cuatro yemas. Tiene que dar las **mismas** cinco órdenes.

Primero, mira. La maestra hace 16 viajes, y en cada mirada se guarda qué se veía y qué hizo ella. Después, la red ajusta sus pesos para parecérsele.
'''), *turno('''
¿Cuánto se aparta de la maestra? El error al cuadrado de siempre: `((dice - haria) ** 2).mean()`.
''', '''def cuanto_se_aparta(dice, haria):
    return ...

prueba = np.array([1.0, 0.0]), np.array([1.0, 2.0])
comprueba(limpio(respuesta_de(cuanto_se_aparta, *prueba)), 2.0)
listo_2 = listo_1 and hecho(cuanto_se_aparta, *prueba)

def estudiar(lecciones, vueltas=30):
    alumna = Alumna()
    ajusta, (ve, nota, haria) = torch.optim.Adam(alumna.parameters(), lr=1e-3), [torch.tensor(cosa) for cosa in lecciones]
    for vuelta in range(vueltas):
        if vuelta == round(0.7 * vueltas):
            ajusta.param_groups[0]["lr"] = 2.5e-4
        for unas in torch.randperm(len(ve)).split(64):
            error = cuanto_se_aparta(alumna(ve[unas], nota[unas]), haria[unas])
            ajusta.zero_grad()
            error.backward()
            ajusta.step()
    return alumna, error.item()

def examinar(alumna, nombre):
    """96 viajes tranquilos y 96 con empujón, siempre los mismos."""
    notas = [round(100 * viajar(alumna, 96, 770, empujon=e)[0].mean()) for e in (0, EMPUJON)]
    print(f"{nombre:<46} {notas[0]:>3} de cada 100. Si le mueven el cilindro, {notas[1]:>3}")
    return notas

if listo_2:
    _, vistas, mesas = viajar(maestra, 16, 771, corrige=maestra)
    plt.figure(figsize=(12, 2.4))
    for n, mirada in enumerate([0, 5, 9, 14, 23]):
        plt.subplot(1, 5, n + 1)
        plt.imshow(vistas[0][16 * mirada, 0], cmap="viridis_r")
        plt.title(f"mirada {mirada + 1}", fontsize=9)
        plt.axis("off")
    plt.show()
    copiona, error = estudiar(vistas)
    print(f"{len(vistas[0])} fotos de 16 viajes. Al copiar se aparta {con_coma(error, 3)}")
    tabla = {"16 viajes mirando": examinar(copiona, "16 viajes mirando a la maestra")}''', [
    '''    return ((dice - haria) ** 2).mean()'''],
    "`((dice - haria) ** 2).mean()`.",
    "Con mirar 16 viajes ya coge 86 de cada 100, solo con una foto borrosa y las yemas. Mira las fotos de arriba: esa mancha que se acerca es **todo** lo que ella ve. Pero si alguien le mueve el cilindro a mitad de camino, baja a 53. La maestra, con el mismo empujón, hacía 91.",
    titulo="Parecerse"), md('''
## 4. Más de lo mismo

Lo primero que se le ocurre a cualquiera: que mire más. Otros 32 viajes de la maestra. En total, 48.
'''), code('''if listo_2:
    _, mas, _ = viajar(maestra, 32, 772, corrige=maestra)
    empollona, error = estudiar([np.concatenate([a, b]) for a, b in zip(vistas, mas)])
    print(f"Al copiar se aparta {con_coma(error, 3)}")
    tabla["48 viajes mirando"] = examinar(empollona, "48 viajes mirando a la maestra")'''), md('''
El error al copiar ha bajado cuatro veces, de 0,020 a 0,005. Con el cilindro quieto, clava los cien. Cualquiera diría que ha terminado.

Y si se lo mueven, 69. Sigue 22 puntos por debajo de la maestra. No es mala suerte: lo hemos repetido con otras tres semillas, y salen 67, 68 y 69. La maestra siempre va por el camino bueno, así que otros 32 viajes suyos enseñan otra vez **el camino bueno**. De cómo se vuelve cuando algo se tuerce, casi nada.

**Buen sitio para parar.**
'''), md('''
## 5. El volante, para la alumna

Vamos a cambiar una sola cosa. Conduce **ella**, con lo poco que sabe. La maestra va al lado, y en cada mirada dice: «yo, aquí, habría hecho esto». No toca el volante. Solo lo apunta.

La alumna se torcerá. De eso se trata: así caen lecciones en los sitios donde ella se mete, y no solo por donde va la maestra. Fíjate en que nadie le mueve el cilindro mientras practica: eso se queda para el examen. Después estudia con todo, lo viejo y lo nuevo. Y otra vez.
'''), *turno('''
Junta las lecciones de antes con las de ahora, una lista detrás de otra: `np.concatenate([antes, ahora])`.
''', '''def juntar(antes, ahora):
    return ...

prueba = np.array([1.0, 2.0]), np.array([3.0])
comprueba(numeros(respuesta_de(juntar, *prueba)) if hecho(juntar, *prueba) else Ellipsis, [1.0, 2.0, 3.0])
listo_3 = listo_2 and hecho(juntar, *prueba)
if listo_3:
    alumna, lecciones = copiona, vistas
    for ronda in [1, 2]:
        _, suyas, _ = viajar(alumna, 16, 772 + ronda, corrige=maestra)               # conduce ella, y corrige la maestra
        lecciones = [juntar(a, b) for a, b in zip(lecciones, suyas)]
        alumna, error = estudiar(lecciones)
        nombre = f"16 mirando y {16 * ronda} conduciendo"
        tabla[nombre] = examinar(alumna, nombre)
    plt.figure(figsize=(8, 3.6))
    sitio = np.arange(len(tabla))
    plt.bar(sitio - 0.2, [n[0] for n in tabla.values()], width=0.4, color=AZUL, label="tranquilo")
    plt.bar(sitio + 0.2, [n[1] for n in tabla.values()], width=0.4, color=ROJO, label="le mueven el cilindro")
    plt.axhline(100 * bien_empujada.mean(), color=ROJO, linestyle=":", label="la maestra, si se lo mueven")
    plt.xticks(sitio, [nombre.replace(" y ", "\\ny ") for nombre in tabla], fontsize=8)
    plt.ylabel("lo coge, de cada 100")
    plt.legend(fontsize=8, loc="lower center", bbox_to_anchor=(0.5, 1), ncol=3)
    plt.show()''', [
    '''    return np.concatenate([antes, ahora])'''],
    "`np.concatenate([antes, ahora])`.",
    """De 69 a 88 cuando le mueven el cilindro, con los **mismos** 48 viajes. Y nadie le ha movido nada mientras practicaba. Ha aprendido a rectificar porque se ha torcido ella sola.

Dos cosas que no esperábamos:

- **La primera ronda la empeora**, de 86 a 52. Le caen encima lecciones de sitios nuevos, y todavía son pocas para ponerlas de acuerdo con las de antes. Si hubiéramos parado ahí, habríamos dicho que el truco no sirve.
- **Los 8 milímetros.** Al principio, la maestra cerraba a menos de 3. Y la alumna, después de conducir, no cogía **ninguno**. Su foto no distingue 3 milímetros de 7, así que ante la misma imagen le decían unas veces «cierra» y otras «no cierres». Se quedaba en medio, y no cerraba nunca. La maestra tiene que mandar cosas que la alumna pueda **ver**.

¿Y si le movemos el cilindro a la maestra, mientras la alumna mira? También funciona: de 88 a 93. Pero para eso tienes que haber pensado **tú** en esa avería. Cuando conduce ella, encuentra sus propios líos, también los que a ti no se te ocurren.""",
    titulo="Lo viejo y lo nuevo"), md('''
## 6. Lo que ve la mano, y lo que toca

La alumna tiene dos sentidos. ¿Para qué usa cada uno? Le tapamos uno cada vez, como en P6.8.
'''), code('''if listo_3:
    for nombre, tapa in [("con los dos sentidos", {}), ("con el ojo tapado", {"ojo": False}), ("con la piel dormida", {"piel": False})]:
        coge, _, mesas = viajar(alumna, 48, 779, **tapa)
        cerradas = np.degrees(mesas.fisica[:, 7:23])[:, [0, 2, 3, 4, 6, 7]].mean(axis=1) > 35
        print(f"{nombre:<22} coge {round(100 * coge.mean()):>3} de cada 100. Cierra la mano {round(100 * cerradas.mean()):>3}, y sube el brazo {round(100 * np.mean(mesas.muneca[:, 2] > 200)):>3}")'''), md('''
Cada sentido tiene su trabajo. Con el ojo tapado no cierra la mano ni una vez: no sabe si ha llegado. Con la piel dormida llega y cierra siempre, los cien, pero no sube **nunca**: se queda esperando a notar que lo tiene. El ojo la lleva; la piel le da permiso. Nadie se lo ha explicado así. Estaba en las órdenes de la maestra, y lo ha copiado.
'''), md('''
## 7. La mente del robot

La maestra tenía un número que decía «mide 45 mm». La alumna, no: tiene una foto. Pero su tercera orden es el tamaño que espera. ¿Lo sabe de verdad? ¿Y desde cuándo?
'''), code('''if listo_3:
    _, lecciones_7, _ = viajar(alumna, 48, 780, corrige=maestra)
    with torch.no_grad():
        dice = alumna(torch.tensor(lecciones_7[0]), torch.tensor(lecciones_7[1])).numpy().reshape(MIRADAS, 48, 5)
    es = lecciones_7[2].reshape(MIRADAS, 48, 5)
    fig, cuadros = plt.subplots(1, 2, figsize=(11, 3.4))
    for mirada, color in [(0, GRIS), (8, AZUL)]:
        cuadros[0].plot(50 + 20 * es[mirada, :, 2], 50 + 20 * dice[mirada, :, 2], "o", color=color, markersize=4, label=f"en la mirada {mirada + 1}")
    cuadros[0].plot([30, 70], [30, 70], color=GRIS, linestyle="--")
    cuadros[0].set_xlabel("mm que mide")
    cuadros[0].set_ylabel("mm que ella cree")
    cuadros[0].legend(fontsize=8)
    cuadros[1].plot(range(1, MIRADAS + 1), 20 * np.abs(dice[:, :, 2] - es[:, :, 2]).mean(axis=1), "o-", color=AZUL)
    cuadros[1].set_xlabel("mirada")
    cuadros[1].set_ylabel("mm que falla")
    plt.show()'''), md('''
Lo sabe, y nadie se lo ha dado como dato: lo saca de la foto. En la primera mirada, con el cilindro lejos, falla 2,3 milímetros. En la sexta, menos de 1.

Y luego pasa algo raro: hacia la mirada 12 **empeora**. Vuelve a las fotos del apartado 3. En la mirada 10 los dedos empiezan a cerrarse, y le tapan el cilindro. No le hace daño, porque el tamaño ya lo decidió antes, con la mano abierta. Al final vuelve a acertar, con el cilindro medio tapado. ¿Cómo?

Lo primero que se sospecha es que lo lee en la postura de sus propios dedos, que quedan más abiertos cuanto más gordo es lo que agarran. Suena bien. Lo hemos comprobado aparte, con otra alumna educada igual que esta, y **no es eso**:

- Con su cilindro puesto, pero los dedos en la postura de otra mano que agarraba uno de otro tamaño, sigue diciendo el tamaño del **cilindro**. Falla 3,5 milímetros. De lo que dicen los dedos se aparta 12.
- Si el cilindro desaparece y los dedos se quedan como estaban, dice unos 30 milímetros, sea cual sea.

Así que lo sigue mirando, por las **rendijas** que dejan los dedos. Una explicación que suena bien también hay que comprobarla.
'''), md('''
## 8. Dónde está el aprendizaje

En dos sitios. En la maestra, lo que aprendió **probando** en P7.2: tres posturas, después de 1.728 intentos. En la alumna, unos cien mil pesos que han aprendido **copiando**. La parte lenta se hizo sin mirar, y la que mira apenas necesitó 48 viajes. Repartirlo así es lo que hace posible todo esto en una Raspberry.

**Con una persona.** Puedes pasarte un año de copiloto y no saber conducir. El primer día al volante te vas a la derecha, el profesor te dice «más a la izquierda», y eso no te lo había enseñado mirarle: a él nunca se le iba. Aprendes de **tus** errores, con alguien al lado que sabe qué hacer con ellos.

**Dónde falla la comparación.** Un profesor se cansa y corrige una vez por minuto. Nuestra maestra corrige en cada mirada, y no se enfada.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Maestra que lo sabe todo, alumna que ve | En las etapas 9 y 11, con tareas largas |
| Que conduzca la alumna | En 10.3, y la maestra serás tú |
| Examinar el viaje entero, no el error | Siempre |
'''), md('''
## 9. Hito 7.7

**Pierde menos de 10 puntos respecto a la maestra.** Con 100 cilindros nuevos, y otra vez con 100 a los que alguien da un empujón.
'''), *turno('''
Los puntos que pierde: `100 * (maestra - alumna)`. Las dos son partes de uno, como 0,95.
''', '''def puntos_que_pierde(nota_maestra, nota_alumna):
    return ...

comprueba(limpio(respuesta_de(puntos_que_pierde, 0.75, 0.5)), 25.0)
listo = listo_3 and hecho(puntos_que_pierde, 0.75, 0.5)''', [
    '''    return 100 * (nota_maestra - nota_alumna)'''],
    "`100 * (nota_maestra - nota_alumna)`.",
    "Si sale negativo, la alumna ha ganado a la maestra. Con cien viajes, dos o tres puntos arriba o abajo son suerte.",
    titulo="Los puntos"), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 2, 3, 5 y este")
    fallos = 1
else:
    for nombre, empujon in [("Tranquilo", 0), ("Le mueven el cilindro", EMPUJON)]:
        de_maestra, de_alumna = [viajar(quien, 100, 7700 + empujon, empujon=empujon)[0].mean() for quien in (maestra, alumna)]
        pierde = puntos_que_pierde(de_maestra, de_alumna)
        print(f"{nombre}: la maestra coge {round(100 * de_maestra)}, y la alumna, {round(100 * de_alumna)}. Pierde {round(pierde)} puntos (tienen que ser menos de 10)", "" if pierde < 10 else "  ← mal")
        fallos = fallos + (pierde >= 10)

if fallos == 0:
    print("HITO 7.7 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `viajar(alumna, 16, 773, corrige=maestra)` | Conduce la alumna. La maestra solo apunta lo que habría hecho |
| `* ~llega` | `~` da la vuelta al sí y al no: si ya ha llegado, no avanza |
| `lecciones_7[2].reshape(MIRADAS, 48, 5)` | Ordena las órdenes: por mirada, por viaje y por orden |
'''), md('''
## 10. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo:

| Orden | Qué hace |
|---|---|
| `lo_que_ve(mesas, azar)` | Una foto de distancias de 64 x 48 por mesa |
| `viajar(conduce, cuantos, semilla, …)` | Hace los viajes, 24 miradas cada uno. Devuelve quién lo ha cogido, las lecciones y las mesas |
| `Alumna()` | La red: un ojo, una piel y cinco órdenes |

## 11. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| La maestra no llega nunca | En `cuanto_avanza` los topes son -20 y 20, con las dos puntas |
| La alumna no cierra la mano en ningún viaje | Ha visto pocos finales. Sube los viajes mirando de 16 a 24 |
| El hito se queda a uno o dos puntos | Una ronda más: cambia `[1, 2]` por `[1, 2, 3]` |

## 12. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Maestra y alumna (*teacher-student*) | Aprender primero haciendo trampa, y copiar después sin ella |
| Destilar | Pasar lo que sabe una red a otra |
| Información privilegiada | Lo que solo se sabe en un simulador |

**Sigue en C7.7**, el cuaderno de ciencia: por qué un error pequeño, repetido, se hace grande.
''')]
