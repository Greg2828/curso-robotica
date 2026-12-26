"""El cuaderno P4.4: tirar de una lámina hasta que resbala, y apretar lo justo. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import HECHO, RECTAS
from comun4 import TACTO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- R. Lo que usa este cuaderno: una lámina apoyada en la yema del índice, y alguien que tira de ella ---
DEDO_ARRIBA = [45, 0, 35, 20] + [5, 0, 5, 5] * 2 + [10, 0, 0, 0]
AZAR = np.random.default_rng(44)

def con_lamina(plano):
    lamina = plano.worldbody.add_body(name="lamina", pos=[0.03, -0.0085, 0.26])
    lamina.add_joint(name="lamina_lado", type=mujoco.mjtJoint.mjJNT_SLIDE, axis=[0, 1, 0])
    lamina.add_joint(name="lamina_alto", type=mujoco.mjtJoint.mjJNT_SLIDE, axis=[0, 0, 1], damping=0.5)
    lamina.add_geom(name="lamina", type=mujoco.mjtGeom.mjGEOM_BOX, size=[0.03, 0.06, 0.001], mass=0.05, rgba=[0.85, 0.93, 1, 0.15],
                    priority=2, friction=[0.5, 0.005, 0.0001], solref=[0.004, 1], solimp=[0.95, 0.99, 0.001, 0.5, 2])
    lamina.add_geom(name="marca", type=mujoco.mjtGeom.mjGEOM_BOX, size=[0.006, 0.006, 0.001], pos=[-0.018, 0, 0.002], mass=0,
                    rgba=[0.05, 0.15, 1, 1], contype=0, conaffinity=0)
    motor = plano.add_actuator(name="tiron", trntype=mujoco.mjtTrn.mjTRN_JOINT, target="lamina_lado")
    motor.set_to_position(kp=2000, kv=20)

montar_tacto(con_lamina)
MATERIALES = {"hielo": 0.12, "madera": 0.35, "cartón": 0.55, "goma": 1.0}          # la mano no los conoce

def de_frente_y_de_lado(ruido=0.01):
    """La piel de tres ejes: con cuántos newtons empuja la lámina de frente (N) y de lado (T)."""
    de_frente, de_lado, nota = 0.0, np.zeros(2), np.zeros(6)
    for n in range(datos.ncon):
        if "lamina" in (modelo.geom(datos.contact[n].geom1).name, modelo.geom(datos.contact[n].geom2).name):
            mujoco.mj_contactForce(modelo, datos, n, nota)
            de_frente, de_lado = de_frente + nota[0], de_lado + nota[1:3]
    return max(de_frente + AZAR.normal(0, ruido), 0), max(float(np.linalg.norm(de_lado)) + AZAR.normal(0, ruido), 0)

def poner_lamina(roce, aprieta, motor=True):
    """Coloca una lámina de ese material, quieta sobre la yema, y la aprieta contra ella con esos newtons."""
    modelo.geom("lamina").friction[0] = roce
    modelo.actuator_gainprm[16, 0] = 2000 if motor else 0
    modelo.actuator_biasprm[16, 1:3] = [-2000, -20] if motor else [0, 0]
    mujoco.mj_resetData(modelo, datos)
    datos.qpos[:16] = np.radians(DEDO_ARRIBA)
    mandar(DEDO_ARRIBA)
    mujoco.mj_forward(modelo, datos)
    datos.joint("lamina_alto").qpos[0] = datos.geom("if_tip").xpos[2] + 0.02 - 0.26
    datos.body("lamina").xfrc_applied[2] = 0.05 * 9.81 - aprieta               # lo que falta o sobra para que apriete justo eso
    mujoco.mj_step(modelo, datos, nstep=500)

def tirar(roce, aprieta, milimetros=6, con_fotos=False):
    """Alguien espera una décima y tira de la lámina hacia un lado, un centímetro por segundo. Una fila cada centésima: lo que ha avanzado
    la lámina, N y T. Con fotos, también las columnas donde el ojo ve la yema y la marca azul."""
    poner_lamina(roce, aprieta)
    diario, fotos = [], []
    for paso in range(-10, round(milimetros * 10)):
        datos.actuator("tiron").ctrl[0] = max(paso, 0) * 0.0001
        mujoco.mj_step(modelo, datos, nstep=5)
        fila = [max(paso, 0) * 0.1, *de_frente_y_de_lado()]
        if con_fotos:
            imagen = foto()
            rojo, verde, azul = (imagen[:, :, n].astype(int) for n in range(3))
            filas, columnas = np.nonzero((azul > 100) & (rojo * 2 < azul) & (verde * 2 < azul))
            fila += [yemas_de(imagen)[0, 0], columnas.mean() if len(columnas) else np.nan]
            fotos.append(imagen)
        diario.append(fila)
    return (np.array(diario), fotos) if con_fotos else np.array(diario)

def aguanta(roce, aprieta, tiron):
    """Aprieta la lámina con esos newtons y tira de ella con esos otros durante medio segundo. ¿Se queda en su sitio?"""
    poner_lamina(roce, aprieta, motor=False)
    for paso in range(100):
        datos.body("lamina").xfrc_applied[1] = tiron * min(paso / 40, 1)
        mujoco.mj_step(modelo, datos, nstep=5)
    return bool(abs(datos.joint("lamina_lado").qpos[0]) < 0.012)

print("Taller listo. Una lámina de cristal descansa sobre la yema del índice.")
'''

P = [md(r'''
# P4.4 · Que no se me caiga

**Etapa 4, se toca. Cuaderno de práctica.** Va después de C4.3.

## Qué vas a hacer hoy

Coge un vaso. No lo piensas, pero estás resolviendo un problema difícil: si aprietas poco, se cae; si aprietas mucho, y es de plástico, lo aplastas. Aprietas **un poco más de lo justo**. ¿Y cómo sabes cuánto es lo justo, si cada cosa resbala distinto?

Hoy la mano lo va a descubrir con una sola yema:

1. Notará cuándo algo **empieza a resbalar**.
2. Encontrará un número que vale para ese material, pese lo que pese.
3. Con ese número, sabrá cuánto apretar **antes** de que se le caiga.

Hay cuatro «✏ Tu turno». Calcula unas dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué es la fuerza normal? ¿Y la tangencial?", "La que empuja en perpendicular a la superficie, y la que va a lo largo de ella (C4.1)."),
    ("Con dos catetos, ¿qué función devuelve el ángulo?", "El arco tangente: `np.arctan2(alto, ancho)` (C1.4)."),
    ("¿Cómo distinguía la mano el temblor de la noticia?", "Si la sorpresa pasa de cuatro veces lo normal, ha ocurrido algo (P4.2)."),
]), md('''
## 1. Preparar el taller

Una lámina de cristal descansa sobre la yema del índice, y alguien la va a mover de lado. La piel de hoy es mejor que la de P4.1: mide lo que empuja **de frente** y lo que empuja **de lado**. Se llama sensor de tres ejes, y existe de verdad. Tiembla un poco.
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + TACTO + CORRECTOR + EXTRA, True), md('''
## 2. Algo se resiste, y de pronto deja de resistirse

Aprieta la yema contra la mesa y tira del dedo hacia un lado, despacio. Al principio no se mueve: la yema se queda **pegada** y el dedo se tuerce. Sigues tirando, y de golpe, ¡zas!, resbala.

Vamos a verlo en la mano. La marca azul está pintada en la lámina.
'''), code('''diario, fotos = tirar(MATERIALES["cartón"], 1.0, con_fotos=True)
mediapy.show_video(fotos, fps=12, width=440)
figura, cuadros = plt.subplots(1, 2, figsize=(11, 3.2))
cuadros[0].plot(diario[:, 0], diario[:, 1], color=GRIS, label="N, de frente")
cuadros[0].plot(diario[:, 0], diario[:, 2], color=ROJO, label="T, de lado")
cuadros[0].set_ylabel("newtons")
cuadros[1].plot(diario[:, 0], diario[:, 3] - diario[0, 3], color=ROJO, label="la yema")
cuadros[1].plot(diario[:, 0], diario[:, 4] - diario[0, 4], color=AZUL, label="la marca de la lámina")
cuadros[1].set_ylabel("píxeles que se ha movido")
for cuadro in cuadros:
    cuadro.set_xlabel("milímetros que ha avanzado la lámina")
    cuadro.legend()
plt.show()'''), md('''
Lee la gráfica de la izquierda como una historia. `N` es lo que aprieta la lámina: un newton. `T` empieza baja (no en cero del todo, porque la yema es curva y la lámina se apoya un poco ladeada) y **sube en cuesta**: la yema se agarra, el dedo se tuerce y tira para volver. Llega un momento en que ya no sube más. Ahí ha resbalado, y a partir de ese punto las dos fuerzas **tiemblan**: la yema va dando saltitos. Es el chirrido de una tiza.

En la de la derecha, la yema acompaña a la lámina un poquito y luego se queda atrás.
'''), md('''
## 3. El número que no cambia

¿Hasta dónde aguanta? Probemos el mismo material apretando distinto. Necesitamos un número que junte `N` y `T`. El que usan los ingenieros es **un ángulo**: hacia dónde empuja la lámina, contado desde la perpendicular.

```text
        N                       N
        ▲                       ▲    ↗
        │                       │  ↗   la fuerza entera
        │                       │↗ )  ← este ángulo
   ═════╧═════             ═════╧════▶ T
   solo de frente:          de frente y de lado:
     0 grados                 cada vez más tumbada
```
'''), *turno('''
Calcula ese ángulo en grados: `np.degrees(np.arctan2(T, N))`.
''', '''def tumbada(N, T):
    return ...

comprueba(limpio(respuesta_de(tumbada, 1.0, 1.0), 1), 45.0)
listo_1 = hecho(tumbada, 1.0, 1.0)
if listo_1:
    plt.figure(figsize=(8, 3.2))
    for aprieta, color in [(0.5, AZUL), (1.0, VERDE), (2.0, ROJO)]:
        diario = tirar(MATERIALES["madera"], aprieta)
        plt.plot(diario[:, 0], tumbada(diario[:, 1], diario[:, 2]), color=color, linewidth=1.5, label=f"apretando {con_coma(aprieta)} newtons")
        print(f"Apretando {con_coma(aprieta)} N, aguanta un tirón de {con_coma(np.median(diario[-25:, 2]), 2)} N")
    plt.xlabel("milímetros que ha avanzado la lámina")
    plt.ylabel("ángulo (grados)")
    plt.legend()
    plt.show()''', [
    '''    return np.degrees(np.arctan2(T, N))'''],
    "Está escrito en el enunciado. Primero lo de lado, y después lo de frente.",
    "Ahí lo tienes. Apretando el doble, aguanta el doble. Pero el ángulo en que resbala es **el mismo** siempre, unos 19 grados. No depende de cuánto aprietas: depende del **material**.",
    titulo="Cuánto se tumba la fuerza"), md('''
> **Para recordar:** mientras la fuerza esté poco tumbada, no resbala, por grande que sea. En cuanto pasa de su ángulo, resbala, por pequeña que sea.
'''), md('''
## 4. Notar el resbalón

A ojo, en la gráfica, se ve. Ahora tiene que verlo ella. ¿Qué cambia en ese instante? Que el ángulo **deja de crecer**. Antes de resbalar subía sin parar; después, se queda plano.
'''), *turno('''
`antes` y `ahora` son los ángulos medios de dos ratitos seguidos, de cinco centésimas cada uno. `ritmo` es cuánto suele subir de un ratito al siguiente mientras está agarrada.

Escribe la condición: ha resbalado si lo que ha subido, `ahora - antes`, es menos de la **cuarta parte** de `ritmo`.
''', '''def se_ha_parado(antes, ahora, ritmo):
    return ...

def cuando_resbala(angulos):
    """La posición de la primera lectura en que resbala, o None si no ha resbalado."""
    media = lambda n: angulos[n:n + 5].mean()
    ritmo = 0
    for n in range(0, len(angulos) - 9):
        ritmo = max(ritmo, media(n + 5) - media(n))                      # lo más deprisa que ha subido hasta ahora
        if ritmo > 1.5 and se_ha_parado(media(n), media(n + 5), ritmo):
            return n + 5
    return None

comprueba([respuesta_de(se_ha_parado, 10.0, a, 4.0) for a in [13.0, 10.5]] if se_ha_parado(1, 2, 3) is not ... else ..., [False, True])
listo_2 = listo_1 and se_ha_parado(1, 2, 3) is not ...
if listo_2:
    for material, roce in MATERIALES.items():
        diario = tirar(roce, 1.0)
        angulos = tumbada(diario[:, 1], diario[:, 2])
        n = cuando_resbala(angulos)
        print(f"{material:<7} resbala cuando la lámina ha avanzado {con_coma(diario[n, 0])} mm" if n is not None else f"{material:<7} no ha resbalado")''', [
    '''    return bool(ahora - antes < ritmo / 4)'''],
    "`bool(ahora - antes < ritmo / 4)`.",
    "El hielo se rinde enseguida, y la goma aguanta mucho más. Fíjate en que no le hemos dicho a qué ángulo resbala cada uno. Lo descubre **porque algo que subía deja de subir**.",
    titulo="Dejó de subir"), md('''
**Buen sitio para parar.**
'''), md('''
## 5. Aprender un material

Para quedarse con el ángulo, la mano mira las lecturas de **después** del resbalón, y se queda con la del medio (la mediana), que no se asusta de los saltitos.

Luego lo guarda de una forma más cómoda para hacer cuentas: la **tangente** de ese ángulo. Es, sencillamente, `T / N` en el momento de resbalar: cuántos newtons de tirón aguanta por cada newton que aprietas. Se llama **coeficiente de rozamiento**, y se escribe con la letra griega μ (se lee «mu»).
'''), *turno('''
Pasa el ángulo a rozamiento: `np.tan(np.radians(angulo))`.
''', '''def rozamiento(angulo):
    return ...

comprueba(limpio(respuesta_de(rozamiento, 45.0)), 1.0)
def aprender_material(roce_secreto, aprieta=1.0):
    """Tira de la lámina, nota cuándo resbala y devuelve el ángulo de resbalón. El secreto solo lo usa el simulador."""
    diario = tirar(roce_secreto, aprieta)
    apoyada = diario[:, 1] > 0.1                                          # cuando da un saltito y no toca, el ángulo no dice nada
    angulos = tumbada(diario[apoyada, 1], diario[apoyada, 2])
    n = cuando_resbala(angulos)
    return float(np.median(angulos[n + 3:] if n is not None else angulos[-10:]))

listo_3 = listo_2 and hecho(rozamiento, 10.0)
if listo_3:
    APRENDIDO = {}
    for material, roce in MATERIALES.items():
        angulo = aprender_material(roce)
        APRENDIDO[material] = float(rozamiento(angulo))
        print(f"{material:<7} resbala a {con_coma(angulo):>4} grados → rozamiento {con_coma(APRENDIDO[material], 2)} | el secreto era {con_coma(roce, 2)}")''', [
    '''    return np.tan(np.radians(angulo))'''],
    "`np.tan(np.radians(angulo))`.",
    "Un tirón de medio segundo por material, y ya se los sabe. Tú haces lo mismo al coger algo raro: le das un tironcito.",
    titulo="Un número para cada material"), md('''
## 6. Apretar lo justo

Ahora viene la utilidad. Alguien va a tirar de la lámina con una fuerza conocida. ¿Cuánto hay que apretar para que no se vaya? (Aquí aprieta el simulador, desde arriba. En la etapa 6 lo hará el pulgar.)

Si por cada newton que aprieto aguanto μ de tirón, para aguantar `T` necesito `T / μ`. Y un poco más, por si acaso.
'''), *turno('''
Escribe cuánto apretar: el tirón entre el rozamiento, multiplicado por `1 + margen`. Un margen de 0,3 es un 30 % de más.
''', '''def lo_justo(tiron, roce, margen=0.3):
    return ...

comprueba(limpio(respuesta_de(lo_justo, 1.0, 0.5, 0.5)), 3.0)
listo = listo_3 and hecho(lo_justo, 1.0, 1.0, 0.1)
if listo:
    TIRON = 0.5
    print("Un tirón de medio newton. Apretando…")
    for material, roce in MATERIALES.items():
        justo = lo_justo(TIRON, APRENDIDO[material], 0)
        pruebas = [aguanta(roce, justo * veces, TIRON) for veces in [0.8, 1.3]]
        print(f"{material:<7} un 20 % menos de lo justo ({con_coma(justo * 0.8, 2)} N): {'aguanta' if pruebas[0] else 'se cae'} | un 30 % más ({con_coma(justo * 1.3, 2)} N): {'aguanta' if pruebas[1] else 'se cae'}")''', [
    '''    return tiron / roce * (1 + margen)'''],
    "`tiron / roce * (1 + margen)`.",
    "Para el mismo tirón, el hielo pide ocho veces más que la goma. Las personas trabajamos con un margen parecido: al levantar un objeto solemos apretar entre un 10 y un 40 % de más, y lo ajustamos en décimas de segundo si resbala.",
    titulo="Un poco más de lo justo"), md('''
## 7. Lo que ve la mano

El ojo también ve el resbalón: la marca azul se separa de la yema roja. ¿Quién se entera antes?
'''), code('''if listo:
    for material in ["madera", "goma"]:
        diario, fotos = tirar(MATERIALES[material], 1.0, con_fotos=True)
        angulos = tumbada(diario[:, 1], diario[:, 2])
        n = cuando_resbala(angulos)
        separacion = diario[:, 4] - diario[:, 3]
        se_nota = np.nonzero(np.abs(separacion - separacion[:3].mean()) > 2)[0]
        print(f"{material:<7} el tacto avisa cuando la lámina ha avanzado {con_coma(diario[n, 0])} mm. El ojo ve que se separan 2 píxeles a los {con_coma(diario[se_nota[0], 0]) if len(se_nota) else '—'} mm")
    poner_lamina(MATERIALES["hielo"], 1.0)
    una = foto()
    poner_lamina(MATERIALES["goma"], 1.0)
    print("Entre la foto de la lámina de hielo y la de goma, cada píxel cambia de media", con_coma(np.abs(una.astype(int) - foto()).mean(), 2), "(de 255)")'''), md('''
**Gana el tacto**, por poco: medio milímetro de lámina, que a esta velocidad es media décima de segundo. Y tiene lógica. El ojo solo puede ver el resbalón **cuando ya ha pasado**, porque necesita que las dos cosas se separen. El tacto lo nota en las fuerzas, justo en el momento en que ocurre.

Y mira la última línea: las fotos del hielo y de la goma son casi idénticas. Si dos cosas se ven igual, el ojo no puede saber cuál resbala. Eso solo se sabe tocando.

| | ¿Qué material es? | ¿Está resbalando? |
|---|---|---|
| El **ojo** | Aquí, ni idea: las dos láminas son iguales | Sí, un poco tarde |
| El **tacto** | Lo descubre con un tironcito | Sí, en el momento |
'''), md('''
## 8. La mente del robot

Tres trampas:
'''), code('''if listo:
    limpia = aprender_material(0.55)
    print("1. Aprende el cartón en seco:", con_coma(rozamiento(limpia), 2), "→ se moja y ahora vale 0,25. Aprieta lo que sabía y…", "aguanta" if aguanta(0.25, lo_justo(0.5, rozamiento(limpia)), 0.5) else "se le cae")
    suave = tirar(1.0, 1.0, milimetros=1)
    n = cuando_resbala(tumbada(suave[:, 1], suave[:, 2]))
    print("2. Tira de la goma solo un milímetro. ¿Ha resbalado?", "sí" if n is not None else "no", "| el ángulo se ha quedado en", con_coma(tumbada(suave[-5:, 1], suave[-5:, 2]).mean(), 0), "grados, y resbala a 45")
    print("3. Le dicen que el tirón será de 0,5 y es de 0,8:", "aguanta" if aguanta(0.55, lo_justo(0.5, rozamiento(limpia)), 0.8) else "se le cae")'''), md('''
**1. ¿Qué percibe y qué se le escapa?**
Percibe hacia dónde la empujan, con mucha finura. Se le escapa el material hasta que tira de él: en la prueba 2, un tironcito demasiado corto solo le dice *«por lo menos hasta aquí aguanta»*.

**2. ¿Qué cree sobre su cuerpo y su entorno?**
Que el cartón es siempre cartón. En la prueba 1 se moja, y no se le ocurre volver a probar. Lo que sabe de un material **caduca**.

**3. ¿Cómo decide?**
Con una división y un margen. El margen es su único seguro contra lo que no sabe. En la prueba 3, un tirón un 60 % mayor se come un margen del 30 %.

**4. ¿Qué ha cambiado dentro al aprender?**
Un número por material. Y ha descubierto algo más hondo: que ese número **no depende** de cuánto aprieta. Eso le ahorra aprenderlo de nuevo para cada peso.

**5. ¿Qué ayuda necesita ahora?**
Un **reflejo**. No fiarse solo de lo que sabía, sino vigilar el ángulo todo el rato y apretar más **mientras** se acerca al límite, antes de que resbale. Para eso tiene que aprender a apretar con una fuerza elegida: el tema 4.5.
'''), md('''
## 9. Dónde está el aprendizaje

La mano ha pasado de *«se me ha caído»* a *«se me va a caer»*. La diferencia es enorme: lo primero es un sensor, y lo segundo, una **predicción**.

**Con un bebé.** Hasta el año, más o menos, agarra todo con demasiada fuerza, resbale o no. Tarda varios años en apretar lo justo **antes** de levantar, según lo que ve y lo que recuerda del objeto. Hasta los ocho años, aproximadamente, no lo hace como un adulto.

**Dónde falla la comparación.** En tu piel hay sensores especiales para el resbalón, que notan vibraciones finísimas. Con ellos corriges en menos de una décima de segundo, sin enterarte. Aquí hay dos números y una regla escrita por ti.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| El ángulo de resbalón | En 6.1 y 6.2, para saber si un agarre es firme |
| Notar que algo deja de subir | En 5.3, al empujar un cubo |
| Apretar lo justo, con margen | En 4.5, 6.4 y 7.4, con el vaso |
| Tirar un poquito para saber | En 7.8, explorar con las manos |
'''), md('''
## 10. Hito 4.4

**El ángulo de resbalón coincide con la teoría, con 1 grado de margen.** Y además tiene que servir para algo: con lo aprendido, sujetar la lámina ante un tirón, sin pasarse apretando más de vez y media lo necesario.

Seis materiales que no ha tocado nunca, cada uno apretado con una fuerza distinta.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 3 a 6")
    fallos = 1
else:
    azar = np.random.default_rng(444)
    for caso in range(6):
        secreto, aprieta, tiron = azar.uniform(0.12, 1.0), azar.uniform(0.6, 2.0), azar.uniform(0.2, 0.6)
        angulo = aprender_material(secreto, aprieta)
        teoria = float(np.degrees(np.arctan(secreto)))
        fuerza = float(lo_justo(tiron, rozamiento(angulo)))
        sujeta, veces = aguanta(secreto, fuerza, tiron), fuerza / (tiron / secreto)
        bien = abs(angulo - teoria) <= 1 and sujeta and veces <= 1.5
        print(f"Material {caso + 1}: resbala a {con_coma(angulo):>4} grados, y la teoría dice {con_coma(teoria):>4} | aprieta {con_coma(veces, 2)} veces lo necesario y {'aguanta' if sujeta else 'se cae'}", "" if bien else "  ← mal")
        if not bien:
            fallos = fallos + 1

if fallos == 0:
    print("HITO 4.4 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `diario, fotos = tirar(..., con_fotos=True)` | Con fotos, devuelve dos cosas |
| `media = lambda n: angulos[n:n + 5].mean()` | Una función corta: la media de cinco lecturas desde la `n` |
| `np.median(...)` | El número del medio, cuando los pones en fila |
| `diario[apoyada, 1]` | La columna 1, solo de las filas donde la yema toca |
'''), md('''
## 11. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de P4.1. Lo nuevo está en R:

| Orden | Qué hace |
|---|---|
| `con_lamina(plano)` | Una lámina que solo puede ir de lado y arriba y abajo, con un motor que la arrastra |
| `poner_lamina(roce, aprieta)` | La deja sobre la yema, con ese rozamiento y esa fuerza |
| `tirar(roce, aprieta)` | La arrastra un centímetro por segundo y apunta N y T cada centésima |
| `aguanta(roce, aprieta, tiron)` | Tira con una fuerza fija y mira si la lámina se ha ido más de 12 milímetros |

El rozamiento que cuenta es el de la lámina, `priority=2`. Si no, MuJoCo usaría el mayor de los dos.

## 12. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| El ángulo sale de más de 45 con el hielo | Has cambiado N por T |
| `cuando_resbala` da siempre 5 | La condición se cumple desde el principio: revisa la cuarta parte |
| Todo se cae | ¿Has multiplicado por el rozamiento en vez de dividir? |
| El ángulo sale bajo | Se están contando lecturas de antes de resbalar |

## 13. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Rozamiento (o fricción) | Lo que se resiste a resbalar |
| Coeficiente de rozamiento, μ | Newtons de tirón que aguanta por cada newton que aprietas |
| Ángulo de resbalón | Lo más tumbada que puede estar la fuerza sin resbalar |
| Margen | Lo que se aprieta de más, por si acaso |

**Sigue en C4.4**, el cuaderno de ciencia: por qué es un cono, por qué da igual el peso, y por qué dos dedos agarran lo que uno no puede.
''')]
