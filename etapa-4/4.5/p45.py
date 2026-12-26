"""El cuaderno P4.5: apretar con la fuerza elegida, contra algo que se mueve. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import HECHO, RECTAS
from comun4 import TACTO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- R. Lo que usa este cuaderno: una balda de cristal encima de la yema del índice ---
DEDO_CURVO = np.array([5, 0, 40, 40] + [0, 0, 0, 0] * 2 + [10, 0, 0, 0], float)
COSAS = {"mesa": 20000, "esponja": 200, "globo": 80}         # lo dura que es cada cosa. La mano no lo sabe
DURO, BLANDO = 3.5, 1.0                                      # la fuerza de los motores del dedo, por radián
AZAR = np.random.default_rng(45)
QUIETO = {}

def con_balda(plano):
    balda = plano.worldbody.add_body(name="balda", pos=[0.09, -0.0085, 0.26], gravcomp=1)
    balda.add_joint(name="balda", type=mujoco.mjtJoint.mjJNT_SLIDE, axis=[0, 0, 1])
    balda.add_geom(name="balda", type=mujoco.mjtGeom.mjGEOM_BOX, size=[0.05, 0.03, 0.002], mass=0.05, rgba=[0.85, 0.93, 1, 0.15],
                   priority=2, friction=[0.3, 0.005, 0.0001], solref=[0.004, 1], solimp=[0.95, 0.99, 0.001, 0.5, 2])
    balda.add_geom(name="marca", type=mujoco.mjtGeom.mjGEOM_BOX, size=[0.007, 0.007, 0.0022], pos=[-0.042, 0.022, 0], mass=0,
                   rgba=[0.05, 0.15, 1, 1], contype=0, conaffinity=0)
    motor = plano.add_actuator(name="brazo", trntype=mujoco.mjtTrn.mjTRN_JOINT, target="balda")
    motor.set_to_position(kp=5000, kv=30)

montar_tacto(con_balda)

def preparar(rigidez):
    """Con los motores así de fuertes, dónde se queda el dedo, a qué altura tocaría la balda y qué giros suben la yema un milímetro."""
    afinar(rigidez, FRENOS_BUENOS)
    if rigidez not in QUIETO:
        balda, yema = modelo.geom("balda"), modelo.geom("if_tip").bodyid[0]
        balda.contype = balda.conaffinity = 0
        ponerse(DEDO_CURVO)
        mujoco.mj_step(modelo, datos, nstep=1000)
        postura, tabla = datos.qpos[:16].copy(), np.zeros((3, modelo.nv))
        mujoco.mj_jacGeom(modelo, datos, tabla, None, modelo.geom("if_tip").id)
        reparto = np.linalg.pinv(np.radians(tabla[[0, 2]][:, [0, 2, 3]]) * 1000) @ np.array([0, 1.0])
        datos.joint("balda").qpos[0] = 0.05
        mujoco.mj_forward(modelo, datos)
        hueco = min(mujoco.mj_geomDistance(modelo, datos, balda.id, g, 0.3, np.zeros(6)) for g in range(modelo.ngeom)
                    if modelo.geom_contype[g] and modelo.geom_bodyid[g] == yema)
        balda.contype = balda.conaffinity = 1
        QUIETO[rigidez] = postura, reparto, 0.05 - hueco
    return QUIETO[rigidez]

class Prueba:
    """El dedo debajo y la balda encima, a unos milímetros de la yema. Se avanza de centésima en centésima."""
    def __init__(self, rigidez, cosa="mesa", alto=0.0, mueve=lambda t: 0.0):
        postura, self.reparto, self.cero = preparar(rigidez)
        self.alto, self.mueve, self.tiempo, dureza = alto, mueve, 0, COSAS[cosa]
        modelo.actuator_gainprm[16, 0] = dureza
        modelo.actuator_biasprm[16, 1:3] = [-dureza, -2 * np.sqrt(dureza * 0.05)]
        mujoco.mj_resetData(modelo, datos)
        datos.qpos[:16] = postura
        datos.joint("balda").qpos[0] = self.cero + (alto + mueve(0)) / 1000
        self.empujar(0)

    def empujar(self, empuje):
        """Manda la yema esos milímetros más arriba de donde descansa, y deja pasar una centésima de segundo."""
        postura = DEDO_CURVO.copy()
        postura[[0, 2, 3]] += empuje * self.reparto
        mandar(postura)
        datos.actuator("brazo").ctrl[0] = self.cero + (self.alto + self.mueve(self.tiempo / 100)) / 1000
        mujoco.mj_step(modelo, datos, nstep=5)
        self.tiempo += 1

    def noto(self):
        return max(newtons()[0] + AZAR.normal(0, 0.02), 0)

def empujon_fijo(rigidez, empuje, alto):
    """Manda subir la yema unos milímetros, sin corregir nada. Devuelve los newtons que acaba haciendo."""
    prueba = Prueba(rigidez, "mesa", alto)
    for paso in range(100):
        prueba.empujar(empuje * min(paso / 40, 1))
    return float(np.mean([prueba.empujar(empuje) or prueba.noto() for _ in range(20)]))

def marca_azul():
    """La fila de la foto donde el ojo ve el cuadrado azul de la balda."""
    imagen = foto().astype(int)
    azules = (imagen[:, :, 2] > 100) & (imagen[:, :, 0] * 2 < imagen[:, :, 2]) & (imagen[:, :, 1] * 2 < imagen[:, :, 2])
    return float(np.nonzero(azules)[0].mean())

def olas(milimetros=3, segundos=3, fase=0):
    return lambda t: milimetros * np.sin(2 * np.pi * t / segundos + fase)

print("Taller listo. Hay una balda de cristal encima del dedo índice.")
'''

P = [md(r'''
# P4.5 · Un newton, ni más ni menos

**Etapa 4, se toca. Cuaderno de práctica.** Va después de C4.4.

## Qué vas a hacer hoy

Pon la palma de tu mano contra la de otra persona, y que ella mueva la suya despacio. Tú la sigues, sin apretar ni separarte. No piensas en **dónde** está tu mano. Piensas en **cuánto** aprieta.

Hasta hoy, la mano solo sabía obedecer órdenes de sitio: *«ve ahí»*. Con eso se rompe una copa. Hoy aprenderá la otra clase de orden, *«aprieta esto»*:

1. Verás que un dedo es un **muelle**, y que puede ser duro o blando.
2. La mano corregirá su empuje con lo que **nota**.
3. Mantendrá 1 newton contra algo que se mueve, sea una mesa, una esponja o un globo.

Un newton es lo que pesa una manzana pequeña. Hay cinco «✏ Tu turno». Calcula unas dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Con cuánta fuerza tira un muelle?", "Rigidez por lo que falta para la meta (P1.5)."),
    ("Un motor al que mandas un ángulo, ¿a qué se parece?", "A un muelle que tira hacia ese ángulo, con un freno (P2.2)."),
    ("¿Cuánto hay que apretar para que algo no resbale?", "El tirón entre el rozamiento, y un poco más (P4.4)."),
]), md('''
## 1. Preparar el taller

El índice está doblado, con la yema hacia arriba. Encima hay una balda de cristal que se puede poner más alta o más baja. El dedo empuja hacia arriba.
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + TACTO + CORRECTOR + EXTRA, True), md('''
## 2. La misma orden, fuerzas distintas

Le mandamos al dedo subir **5 milímetros** más arriba de donde descansa. No puede: está la balda. Así que empuja contra ella. ¿Con cuánta fuerza?

Lo probamos con la balda a cinco alturas, y con dos dedos: uno con los motores **duros** y otro con los motores **blandos**.
'''), code('''alturas = np.array([4, 2, 0, -2, -4])
fuerzas = {nombre: np.array([empujon_fijo(rigidez, 5, alto) for alto in alturas]) for nombre, rigidez in [("duro", DURO), ("blando", BLANDO)]}
plt.figure(figsize=(7, 3.2))
for (nombre, fila), color in zip(fuerzas.items(), [ROJO, AZUL]):
    plt.plot(5 - alturas, fila, "o-", color=color, label=f"dedo {nombre}")
    print(f"Dedo {nombre:<6}", "  ".join(f"{con_coma(f, 2)} N" for f in fila))
plt.xlabel("milímetros que le faltan para llegar a donde le han mandado")
plt.ylabel("newtons")
plt.legend()
plt.show()'''), md('''
La orden era **la misma** las diez veces, y las fuerzas van de casi nada a varios newtons. Con una orden de sitio, la fuerza la decide **la balda**, no tú.

Pero hay un orden en este lío: cada dedo dibuja casi una recta. Cuanto más le falta, más empuja. Es la ley del muelle. Y la cuesta de esa recta es su **rigidez**: los newtons de más que cuesta cada milímetro.
'''), *turno('''
Calcula la rigidez de la yema entre dos puntos: lo que ha crecido la fuerza, dividido entre los milímetros que ha crecido lo que falta.
''', '''def rigidez_de(fuerza_antes, fuerza_despues, milimetros):
    return ...

comprueba(limpio(respuesta_de(rigidez_de, 1.0, 3.0, 4.0)), 0.5)
listo_1 = hecho(rigidez_de, 1.0, 2.0, 1.0)
if listo_1:
    RIGIDEZ = {nombre: float(rigidez_de(fila[0], fila[-1], 8)) for nombre, fila in fuerzas.items()}
    for nombre, k in RIGIDEZ.items():
        print(f"Dedo {nombre:<6} {con_coma(k, 2)} newtons por milímetro")''', [
    '''    return (fuerza_despues - fuerza_antes) / milimetros'''],
    "`(fuerza_despues - fuerza_antes) / milimetros`. Con paréntesis en la resta.",
    "El mismo dedo puede ser tres o cuatro veces más blando sin cambiar una sola pieza. Solo hemos cambiado un número en los motores. Tú haces lo mismo al tensar o relajar los músculos.",
    titulo="Lo duro que es un dedo"), md('''
## 3. Primer intento: a ciegas

Si el dedo es un muelle y conocemos su rigidez, podemos hacer una cuenta. ¿Cuánto hay que mandarle que suba, por encima de la balda, para que apriete 1 newton?
'''), *turno('''
Despeja los milímetros de `fuerza = rigidez × milímetros`.
''', '''def cuanto_empujar(quiero, rigidez):
    return ...

comprueba(limpio(respuesta_de(cuanto_empujar, 1.0, 0.25)), 4.0)
listo_2 = listo_1 and hecho(cuanto_empujar, 1.0, 1.0)
if listo_2:
    print("Quiere 1 newton. Cree que la balda está a 4 milímetros. Pero está…")
    for nombre, rigidez in [("duro", DURO), ("blando", BLANDO)]:
        orden = 4 + cuanto_empujar(1.0, RIGIDEZ[nombre])
        salen = [empujon_fijo(rigidez, orden, alto) for alto in [7, 4, 1]]
        print(f"Dedo {nombre:<6} 3 mm más arriba: {con_coma(salen[0], 2)} N | donde cree: {con_coma(salen[1], 2)} N | 3 mm más abajo: {con_coma(salen[2], 2)} N")''', [
    '''    return quiero / rigidez'''],
    "`quiero / rigidez`.",
    "Cuando la balda está donde cree, sale más o menos. En cuanto se equivoca 3 milímetros, y el ojo se equivoca en eso, el duro o no llega o aprieta el triple. El **blando** también falla, pero mucho menos.",
    titulo="Una cuenta sin mirar"), md('''
> **Para recordar:** si no sabes bien dónde está algo, ve **blando**. Un error de sitio se convierte en un error de fuerza, y la rigidez es lo que los multiplica.

Es lo que haces al buscar el interruptor a oscuras: la mano va floja.
'''), md('''
## 4. Segundo intento: corregir con lo que nota

La mano tiene tacto. ¿Por qué adivinar? Cien veces por segundo puede preguntarse: *«¿aprieto menos de lo que quiero? Pues empujo un poco más»*.
'''), *turno('''
Escribe el empuje nuevo: el de antes, más `ganancia * (quiero - noto)`. Si nota de menos, crece; si nota de más, mengua.
''', '''def corregir(empuje, noto, quiero, ganancia):
    return ...

comprueba(limpio(respuesta_de(corregir, 10.0, 0.5, 1.0, 2.0)), 11.0)
listo_3 = listo_2 and hecho(corregir, 1.0, 1.0, 1.0, 1.0)
if listo_3:
    figura, cuadros = plt.subplots(1, 2, figsize=(11, 3.2), sharey=True)
    for cuadro, (nombre, rigidez) in zip(cuadros, [("duro", DURO), ("blando", BLANDO)]):
        for ganancia, color in [(0.05, GRIS), (1.0, ROJO)]:
            prueba, empuje, diario = Prueba(rigidez, "mesa", alto=3), 0.0, []
            for paso in range(200):
                noto = prueba.noto()
                empuje = float(np.clip(corregir(empuje, noto, 1.0, ganancia), 0, 40))
                prueba.empujar(empuje)
                diario.append(noto)
            cuadro.plot(np.arange(200) / 100, diario, color=color, linewidth=1.2, label=f"ganancia {con_coma(ganancia, 2)}")
            print(f"Dedo {nombre:<6} ganancia {con_coma(ganancia, 2)}: en el último medio segundo, entre {con_coma(min(diario[-50:]), 2)} y {con_coma(max(diario[-50:]), 2)} N")
        cuadro.axhline(1, color=VERDE, linewidth=1)
        cuadro.set_title(f"dedo {nombre}", fontsize=10)
        cuadro.set_xlabel("segundos")
        cuadro.legend()
    cuadros[0].set_ylabel("newtons")
    plt.show()''', [
    '''    return empuje + ganancia * (quiero - noto)'''],
    "`empuje + ganancia * (quiero - noto)`.",
    "Ya no hace falta saber dónde está la balda, ni lo rígido que es el dedo. Pero mira las líneas rojas: con la misma ganancia, el dedo **duro tiembla** y el blando se queda clavado en 1.",
    titulo="Un poco más, un poco menos"), md('''
¿Por qué tiembla el duro? Porque en él cada milímetro son muchos newtons. Nota que le falta un poco, sube un milímetro, y se **pasa**. Baja, y se vuelve a pasar. Es quien conduce dando volantazos. En C4.5 calcularás exactamente dónde está el límite.

La otra solución, bajar la ganancia, también sirve, pero se paga con lentitud: es la línea gris.

> **Para recordar:** blando **y** atento. La blandura perdona los errores rápidos, y el tacto corrige los lentos.

**Buen sitio para parar.**
'''), md('''
## 5. Llegar sin dar un golpe

Fíjate otra vez en la línea roja del dedo blando: antes de calmarse hay un **pico**. Mientras el dedo va por el aire no nota nada, así que cree que le falta 1 newton entero, y acelera. Cuando llega a la balda, le pega.
'''), *turno('''
Ponle un tope a cada paso: que `paso` no pueda ser mayor que `tope` ni menor que `-tope`. `np.clip(paso, minimo, maximo)` hace justo eso.
''', '''def con_tope(paso, tope):
    return ...

comprueba([limpio(con_tope(p, 0.2)) for p in [0.05, 1.0, -3.0]] if con_tope(1, 1) is not ... else Ellipsis, [0.05, 0.2, -0.2])
listo_4 = listo_3 and hecho(con_tope, 1.0, 1.0)

def apretar(quiero, cosa="mesa", alto=4, mueve=lambda t: 0.0, segundos=7, rigidez=BLANDO, ganancia=1.0, tope=0.2, sordo=False, fotos=None):
    """Aprieta esa cosa con esa fuerza, corrigiendo cien veces por segundo. Devuelve los newtons y el empuje en cada centésima."""
    prueba, empuje, diario = Prueba(rigidez, cosa, alto, mueve), 0.0, []
    for paso in range(round(segundos * 100)):
        noto = 0.0 if sordo else prueba.noto()
        paso_nuevo = con_tope(corregir(empuje, noto, quiero, ganancia) - empuje, tope)
        empuje = float(np.clip(empuje + paso_nuevo, 0, 40))               # y nunca más de 4 centímetros: por seguridad
        prueba.empujar(empuje)
        diario.append([newtons()[0], empuje])
        if fotos is not None and paso % 8 == 0:
            fotos.append(foto())
    return np.array(diario)

if listo_4:
    for nombre, tope in [("sin tope", 100), ("con tope", 0.2)]:
        diario = apretar(1.0, tope=tope, segundos=2)
        print(f"{nombre}: el golpe al llegar es de {con_coma(diario[:, 0].max())} N, y toca a las {np.argmax(diario[:, 0] > 0.05)} centésimas")''', [
    '''    return np.clip(paso, -tope, tope)'''],
    "`np.clip(paso, -tope, tope)`.",
    "El golpe desaparece, y solo cuesta unas centésimas más. Dos décimas de milímetro por centésima son 2 centímetros por segundo. Las personas hacemos lo mismo: la mano va deprisa por el aire y frena justo antes de tocar.",
    titulo="Sin prisa al final"), md('''
## 6. Contra algo que se mueve

Ahora, la prueba de las palmas. La balda sube y baja 3 milímetros, sin avisar, y puede ser dura como una **mesa**, blanda como una **esponja** o más blanda aún, como un **globo**. La mano no sabe cuál le ha tocado.
'''), code('''if listo_4:
    fotos = []
    apretar(1.0, "globo", mueve=olas(), fotos=fotos)
    mediapy.show_video(fotos, fps=12, width=440)
    figura, cuadros = plt.subplots(1, 2, figsize=(11, 3.2))
    for cosa, color in zip(COSAS, [ROJO, VERDE, AZUL]):
        diario = apretar(1.0, cosa, mueve=olas())
        tiempo = np.arange(len(diario)) / 100
        cuadros[0].plot(tiempo, diario[:, 0], color=color, linewidth=1.2, label=cosa)
        cuadros[1].plot(tiempo, diario[:, 1], color=color, linewidth=1.5, label=cosa)
        print(f"{cosa:<8} entre {con_coma(diario[200:, 0].min(), 2)} y {con_coma(diario[200:, 0].max(), 2)} N")
    sin_corregir = Prueba(BLANDO, "mesa", 4, olas())
    fijo = []
    for paso in range(700):
        sin_corregir.empujar(min(paso * 0.2, 4 + cuanto_empujar(1.0, RIGIDEZ["blando"])))
        fijo.append(newtons()[0])
    cuadros[0].plot(tiempo, fijo, color=GRIS, linewidth=1, label="mesa, sin corregir")
    cuadros[0].axhspan(0.8, 1.2, color=VERDE, alpha=0.1)
    for cuadro, titulo in zip(cuadros, ["newtons", "empuje (milímetros)"]):
        cuadro.set_ylabel(titulo)
        cuadro.set_xlabel("segundos")
        cuadro.legend(fontsize=8)
    plt.show()'''), md('''
Las dos gráficas juntas lo explican todo. A la izquierda, la **fuerza** está casi quieta. A la derecha, el **empuje** no para de moverse. Con una orden de sitio es justo al revés: el sitio quieto, y la fuerza bailando.

> **Para recordar:** no puedes elegir el sitio **y** la fuerza a la vez en la misma dirección. Eliges uno, y el otro lo decide el mundo.
'''), md('''
## 7. Lo que ve la mano

¿Es blando o duro? Suena a pregunta para el tacto. Pero cuando la mano aprieta con 1 newton, la yema nota **1 newton** en los tres casos. El tacto solo no lo sabe.

Y el ojo, sin tocar, ve tres baldas iguales. Tampoco lo sabe.

Lo saben **entre los dos**: el tacto dice cuánto aprieta más, y el ojo, cuánto **se hunde**.
'''), *turno('''
La mano aprieta primero con 0,3 newtons y luego con 1. `foto_1` y `foto_2` son la fila de la foto donde el ojo ve el **cuadrado azul** pintado en la balda en cada caso. (Cuanto más arriba en la foto, menor es la fila.)

Calcula la **blandura**: los píxeles que ha cedido, `foto_1 - foto_2`, entre los newtons de más, `fuerza_2 - fuerza_1`.
''', '''def blandura(foto_1, foto_2, fuerza_1, fuerza_2):
    return ...

comprueba(limpio(respuesta_de(blandura, 100.0, 96.0, 0.5, 1.0)), 8.0)
listo = listo_4 and hecho(blandura, 1.0, 1.0, 0.0, 1.0)

def palpar(cosa, alto=4):
    vistas = []
    for quiero in [0.3, 1.0]:
        apretar(quiero, cosa, alto, segundos=3)
        vistas.append(marca_azul())
    return float(blandura(*vistas, 0.3, 1.0))

if listo:
    for cosa in COSAS:
        print(f"{cosa:<8} blandura: {con_coma(palpar(cosa) + 0):>4} píxeles por newton")''', [
    '''    return (foto_1 - foto_2) / (fuerza_2 - fuerza_1)'''],
    "Una resta entre otra resta, cada una con sus paréntesis.",
    "Tres números bien distintos. Ninguno de los dos sentidos tenía la respuesta, y al juntarlos **aparece**. No es promediar, como en P4.3. Es algo nuevo, que solo existe en la relación entre lo que haces, lo que ves y lo que sientes.",
    titulo="Ver y tocar a la vez"), md('''
| | ¿Cuánto aprieto? | ¿Cuánto se hunde? | ¿Es blando? |
|---|---|---|---|
| El **ojo** | No lo ve | Sí | Él solo, no |
| El **tacto** | Sí | No lo nota | Él solo, no |
| **Juntos** | Sí | Sí | **Sí** |
'''), md('''
## 8. La mente del robot

Tres trampas:
'''), code('''if listo:
    diario = apretar(1.0, "mesa", sordo=True, segundos=4)
    print("1. Se le desenchufa el sensor y nota siempre 0. Acaba apretando con", con_coma(diario[-1, 0]), "N, y porque hay un tope de seguridad")
    diario = apretar(1.0, "mesa", mueve=lambda t: 0.0 if t < 3 else 60.0, segundos=6)
    print("2. Le quitan la balda de repente. En los 3 segundos siguientes, el dedo sube", con_coma(diario[-1, 1] - diario[299, 1], 0), "mm buscándola")
    diario = apretar(1.0, "mesa", mueve=olas(3, 0.6))
    print("3. La balda sube y baja cinco veces más deprisa: aprieta entre", con_coma(diario[200:, 0].min()), "y", con_coma(diario[200:, 0].max()), "N")'''), md('''
**1. ¿Qué percibe y qué se le escapa?**
Percibe cuánto aprieta. Se le escapa si **está tocando algo**: para ella, no notar nada y no apretar bastante son lo mismo.

**2. ¿Qué cree sobre su cuerpo y su entorno?**
Que siempre hay algo delante. En la prueba 2 se lo quitan, y persigue un fantasma hasta el final de su recorrido.

**3. ¿Cómo decide?**
Con una sola regla: si falta, más. No tiene ni idea de lo que hace por el camino. En la prueba 3 va siempre por detrás, porque solo reacciona **después** de notarlo.

**4. ¿Qué ha cambiado dentro al aprender?**
La clase de orden que entiende. Antes obedecía a un sitio; ahora, también a una fuerza.

**5. ¿Qué ayuda necesita ahora?**
Desconfiar de su propio sensor. La prueba 1 es la avería **más peligrosa** de un robot que controla fuerza: un cable suelto y aprieta sin parar. Por eso en la industria hay siempre un tope que no depende del sensor. Tú se lo has puesto: 4 centímetros.
'''), md('''
## 9. Dónde está el aprendizaje

Hoy no ha aprendido una red. Ha aprendido una manera de **estar en contacto** con el mundo sin pelearse con él. Los próximos temas la dan por hecha.

**Con un bebé.** Entre los seis y los diez meses, si le das superficies duras y blandas, no las trata igual: golpea más las duras y aprieta más las blandas. Ya ha descubierto que cada cosa **responde** de una manera.

**Dónde falla la comparación.** Tus músculos pueden ponerse duros o blandos por parejas, tirando a la vez de los dos lados, y lo hacen **antes** de tocar, según lo que esperas. Aquí la rigidez la has elegido tú.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Apretar con la fuerza elegida | En la etapa 6, con dos dedos y un cubo en medio |
| Blando y atento | En 7.3, posar un objeto sin golpe |
| Seguir lo que se mueve | En 9.1, un cajón que manda por dónde ir |
| Empujar hasta notar | En 11.3, encajar una pieza a tientas |
| La blandura, entre el ojo y el tacto | En 7.8, reconocer objetos palpando |
'''), md('''
## 10. Hito 4.5

**Mantener 1 newton, con un margen de 0,2, durante 5 segundos.** Aquí, además, moviéndole la balda, a una altura que no sabe, contra las tres cosas, y sin dar golpes al llegar. Y tres casos más con otra fuerza, elegida al azar.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 7")
    fallos = 1
else:
    azar = np.random.default_rng(455)
    for caso in range(6):
        cosa = list(COSAS)[caso % 3]
        quiero = 1.0 if caso < 3 else float(azar.uniform(0.7, 1.4))
        diario = apretar(quiero, cosa, azar.uniform(3, 8), olas(azar.uniform(2, 3), azar.uniform(3, 4), azar.uniform(0, 6)))[:, 0]
        cinco_segundos = diario[200:]
        bien = np.abs(cinco_segundos - quiero).max() <= 0.2 and diario.max() <= quiero + 0.4
        print(f"{cosa:<8} quiere {con_coma(quiero, 2)} N: entre {con_coma(cinco_segundos.min(), 2)} y {con_coma(cinco_segundos.max(), 2)} durante 5 segundos. Al llegar, {con_coma(diario[:200].max(), 2)}", "" if bien else "  ← mal")
        if not bien:
            fallos = fallos + 1

if fallos == 0:
    print("HITO 4.5 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `mueve=lambda t: 0.0` | Una función de una línea: para cualquier `t`, cero. La balda no se mueve |
| `corregir(...) - empuje` | El paso que quería dar, para ponerle el tope |
| `np.argmax(diario[:, 0] > 0.05)` | La primera centésima en que se cumple |
| `prueba.empujar(5) or prueba.noto()` | `empujar` no devuelve nada, así que se queda con lo que nota después |
| `list(COSAS)[caso % 3]` | Va rotando: mesa, esponja, globo, mesa… |
'''), md('''
## 11. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo está en R:

| Orden | Qué hace |
|---|---|
| `preparar(rigidez)` | Mira dónde descansa el dedo con esos motores (uno blando cuelga un poco) y qué giros suben la yema |
| `Prueba(rigidez, cosa, alto, mueve)` | Coloca la balda a esos milímetros de la yema, con la dureza de esa cosa |
| `.empujar(empuje)` | Da la orden y deja pasar una centésima |
| `.noto()` | Los newtons de la yema, con su temblor |
| `mj_jacGeom` | La tabla de efectos de P3.7, calculada por MuJoCo |

## 12. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| La fuerza se dispara | Has puesto `noto - quiero`: cuando nota de más, empuja más |
| Se queda siempre en 0 | La corrección no se suma al empuje de antes |
| El hito falla «al llegar» | El tope no está frenando. Mira el signo de `-tope` |
| Tiembla | Demasiada ganancia para lo duro que es el dedo |

## 13. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Rigidez | Los newtons que cuesta cada milímetro |
| Control de posición | Mandar un sitio, y que la fuerza sea la que salga |
| Control de fuerza | Mandar una fuerza, y que el sitio sea el que salga |
| Impedancia | Cómo responde algo cuando lo empujas: como un muelle duro, blando, con más o menos freno |

**Sigue en C4.5**, el cuaderno de ciencia: cuándo tiembla y cuándo no, con una sola multiplicación.
''')]
