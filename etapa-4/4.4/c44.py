"""El cuaderno C4.4: la rampa, el cono de rozamiento y agarrar con dos dedos. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- R. Lo que usa este cuaderno: una rampa que se inclina y una pinza de dos dedos ---
CIELO = """<mujoco><option cone="elliptic" impratio="10"/><worldbody><light pos="0 0 3"/><geom name="suelo" type="plane" size="2 2 0.1" rgba="0.55 0.62 0.68 1"/>"""

def abrir_rampa(grados, roce, kilos=0.5, lado=0.1):
    """Un cubo quieto en lo alto de una rampa con esa inclinación."""
    s, c, alto = np.sin(np.radians(grados)), np.cos(np.radians(grados)), 0.01 + lado / 2
    x, z = -0.3 * c + alto * s, 0.45 + 0.3 * s + alto * c
    abrir(CIELO + f\'\'\'<geom name="tabla" type="box" size="0.45 0.12 0.01" pos="0 0 0.45" euler="0 {grados} 0" rgba="0.45 0.5 0.55 1"/>
<body name="cubo" pos="{x} 0 {z}" euler="0 {grados} 0"><freejoint name="cubo"/><geom name="cubo" type="box" size="{lado / 2} {lado / 2} {lado / 2}" mass="{kilos}"
 rgba="1 0.05 0.05 1" priority="1" friction="{roce} 0.005 0.0001"/></body></worldbody></mujoco>\'\'\', regla=False)

def ha_bajado(grados, roce, segundos=0.6, **como):
    """Suelta el cubo en la rampa y devuelve los metros que ha resbalado en ese tiempo."""
    abrir_rampa(grados, roce, **como)
    mujoco.mj_step(modelo, datos, nstep=100)
    antes = datos.body("cubo").xpos.copy()
    mujoco.mj_step(modelo, datos, nstep=round(segundos / 0.002))
    return float(np.linalg.norm(datos.body("cubo").xpos - antes))

def angulo_de_la_rampa(roce, **como):
    """Va inclinando la rampa de medio en medio grado hasta que el cubo resbala más de un centímetro."""
    grados = 1.0
    while ha_bajado(grados, roce, **como) < 0.01:
        grados += 0.5
    return grados

def pinza(aprieta, roce, kilos=0.3):
    """Dos dedos aprietan un cubo por los lados, y se quita el suelo de debajo. ¿Lo sujetan? Devuelve sí o no, y una foto."""
    dedo = \'\'\'<body name="{0}" pos="{1} 0 0.6"><joint name="{0}" type="slide" axis="1 0 0"/><geom type="capsule" size="0.03" fromto="0 -0.02 0 0 0.02 0" mass="0.2" rgba="{2} 1"/></body>\'\'\'
    abrir(CIELO + dedo.format("izquierdo", -0.081, "0.12 0.44 0.84") + dedo.format("derecho", 0.081, "0.06 0.54 0.37")
          + f\'\'\'<body name="cubo" pos="0 0 0.6"><freejoint name="cubo"/><geom name="cubo" type="box" size="0.05 0.05 0.05" mass="{kilos}" rgba="1 0.05 0.05 1"
 priority="1" friction="{roce} 0.005 0.0001"/></body></worldbody><actuator><motor name="i" joint="izquierdo"/><motor name="d" joint="derecho"/></actuator></mujoco>\'\'\', regla=False)
    datos.ctrl[:] = [aprieta, -aprieta]
    datos.body("cubo").xfrc_applied[2] = kilos * 9.81                     # al principio, alguien lo sostiene por debajo
    mujoco.mj_step(modelo, datos, nstep=200)
    datos.body("cubo").xfrc_applied[2] = 0
    mujoco.mj_step(modelo, datos, nstep=300)
    return bool(datos.body("cubo").xpos[2] > 0.58), foto()

print("Taller listo.")
'''

C = [md(r'''
# C4.4 · El cono

**Etapa 4, se toca. Cuaderno de ciencia.** Acompaña a P4.4.

## Qué vas a entender hoy

En P4.4 la mano descubrió que cada material resbala a **su** ángulo, apriete lo que apriete. Hoy verás por qué, y qué dibujo tiene en la cabeza un ingeniero cuando mira una mano que agarra.

1. La rampa: por qué el peso no importa.
2. El **cono**: todas las fuerzas que un contacto aguanta.
3. Por qué con un dedo no se coge nada, y con dos sí.
4. Tres cosas del rozamiento que parecen mentira.

Hay cuatro «✏ Tu turno». Calcula hora y media; el final del apartado 3 es buen sitio para parar.
'''), recuerda([
    ("Un cubo está en una rampa. ¿Qué parte de su peso aprieta, y cuál lo arrastra?", "Aprieta el peso por el coseno, y arrastra el peso por el seno (C4.1)."),
    ("¿Qué es el coeficiente de rozamiento?", "Los newtons de tirón que aguanta un contacto por cada newton que lo aprieta (P4.4)."),
    ("Si las fuerzas no se compensan, ¿qué hace la cosa?", "Se acelera: fuerza entre masa (C1.3)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + CORRECTOR + EXTRA, True), md('''
## 2. La rampa que se levanta

Pon un libro en una bandeja e inclínala despacio. Aguanta, aguanta… y de pronto se va. Ese ángulo es el de P4.4, y ahora vas a predecirlo.

Lo que **aprieta** es `peso × coseno`. Lo que **arrastra**, `peso × seno`. Resbala cuando lo segundo llega a μ veces lo primero:
'''), md(r'''
$$\text{peso} \cdot \sin\theta = \mu \cdot \text{peso} \cdot \cos\theta \;\;\Rightarrow\;\; \frac{\sin\theta}{\cos\theta} = \mu \;\;\Rightarrow\;\; \tan\theta = \mu$$

Mira qué ha pasado en el medio: el **peso** está a los dos lados y se va. Un camión y una caja de cerillas, del mismo material, resbalan en la misma cuesta. (El seno entre el coseno se llama **tangente**.)
'''), *turno('''
Despeja el ángulo: es el arco tangente de μ, en grados.
''', '''def angulo_de_resbalon(roce):
    return ...

comprueba(limpio(respuesta_de(angulo_de_resbalon, 1.0), 1), 45.0)
if hecho(angulo_de_resbalon, 0.5):
    fotos = []
    for roce, kilos, lado in [(0.2, 0.5, 0.1), (0.5, 0.5, 0.1), (0.5, 5, 0.1), (0.5, 0.5, 0.05)]:
        medido = angulo_de_la_rampa(roce, kilos=kilos, lado=lado)
        fotos.append(foto())
        print(f"rozamiento {con_coma(roce)}, {con_coma(kilos)} kilos, cubo de {con_coma(lado * 100, 0)} cm → en la rampa resbala a {con_coma(medido)} grados | la cuenta dice {con_coma(angulo_de_resbalon(roce))}")
    mediapy.show_images(fotos, width=260)''', [
    '''    return np.degrees(np.arctan(roce))'''],
    "`np.degrees(np.arctan(roce))`.",
    "La rampa sube de medio en medio grado, y por eso el medido se pasa un pelín. Diez veces más peso: el mismo ángulo. Y un cubo más pequeño, con la cuarta parte de suelo tocando: el mismo también.",
    titulo="Cuándo se va"), md(r'''
## 3. El cono

Ahora quítate de la cabeza la rampa y piensa en un contacto cualquiera: una yema contra un vaso. La fuerza puede venir tumbada hacia delante, hacia atrás, a un lado, al otro… En todas las direcciones aguanta hasta el mismo ángulo. Si dibujas todas las flechas que aguanta, sale un **cono** de helado, con la punta en el contacto:

```text
        \      n      /
         \     ▲     /        dentro del cono: agarra
          \    │    /
    ·      \   │   /     ·    fuera del cono: resbala
            \  │  /
             \ │ /  ) ángulo de resbalón
    ══════════\│/══════════   superficie
```

Cuanto más rozamiento, más ancho. El del hielo es una aguja; el de la goma, un embudo.
'''), *turno('''
¿Está una fuerza dentro del cono? `N` es su parte de frente, `fuerza @ n`. `T` es el largo de lo que queda al quitarle esa parte.

Escribe la respuesta: que `T` sea menor o igual que `roce * N`. (Si `N` es negativo, está tirando hacia fuera, y sale que no: un dedo no sabe tirar.)
''', '''def dentro_del_cono(fuerza, n, roce):
    N = fuerza @ n
    T = np.linalg.norm(fuerza - N * n)
    return ...

arriba = np.array([0.0, 0.0, 1.0])
sin_hacer = dentro_del_cono(arriba, arriba, 1) is ...
comprueba(Ellipsis if sin_hacer else [dentro_del_cono(np.array(f), arriba, 0.5) for f in [[0.4, 0, 1.0], [0.4, 0.4, 1.0], [0, 0, -1.0]]], [True, False, False])
if not sin_hacer:
    azar = np.random.default_rng(0)
    flechas = np.column_stack([azar.uniform(-1.5, 1.5, 4000), azar.uniform(-0.05, 0.05, 4000), azar.uniform(0, 1, 4000)])
    figura, cuadros = plt.subplots(1, 3, figsize=(11, 3), sharey=True)
    for cuadro, (material, roce) in zip(cuadros, [("hielo", 0.12), ("cartón", 0.55), ("goma", 1.0)]):
        bien = np.array([dentro_del_cono(f, arriba, roce) for f in flechas])
        cuadro.plot(*flechas[~bien][:, [0, 2]].T, ".", color="#d5dadd", markersize=3)
        cuadro.plot(*flechas[bien][:, [0, 2]].T, ".", color=VERDE, markersize=3)
        cuadro.set_title(f"{material}: aguanta el {con_coma(100 * bien.mean(), 0)} % de estas fuerzas", fontsize=10)
        cuadro.set_xlabel("T, de lado")
    cuadros[0].set_ylabel("N, de frente")
    plt.show()''', [
    '''    return bool(T <= roce * N)'''],
    "`bool(T <= roce * N)`.",
    "Es el cono, cortado por la mitad. Todo lo verde es gratis: el rozamiento se encarga él solo de oponer justo la fuerza que haga falta. Lo gris hay que evitarlo.",
    titulo="Dentro o fuera"), md('''
> **Para recordar:** el rozamiento no es una fuerza fija. Es una fuerza que **se adapta**, hasta un tope. El tope lo pones tú, apretando.

**Buen sitio para parar.**
'''), md('''
## 4. Uno no puede, dos sí

Intenta levantar un vaso con un solo dedo, empujando de lado. Imposible: lo empujas y se va. Con dos dedos enfrentados, los empujones se anulan, y quedan los **dos rozamientos** hacia arriba.

```text
      ↑ μN            ↑ μN          hacia arriba: 2 μ N
   ──►│▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│◄──          hacia abajo:  peso
    N │▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓│ N
              │
              ▼ peso
```
'''), *turno('''
¿Cuánto tiene que apretar cada dedo, como poco? Despeja `N` de `2 × roce × N = peso`.
''', '''def lo_minimo(peso, roce):
    return ...

comprueba(limpio(respuesta_de(lo_minimo, 6.0, 0.5)), 6.0)
if hecho(lo_minimo, 1.0, 1.0):
    fotos = []
    for roce in [0.3, 0.8]:
        justo = lo_minimo(0.3 * 9.81, roce)
        for veces in [0.85, 1.15]:
            sujeta, imagen = pinza(justo * veces, roce)
            fotos.append(imagen)
            print(f"rozamiento {con_coma(roce)}: hacen falta {con_coma(justo, 2)} N. Con {con_coma(justo * veces, 2)}, {'lo sujeta' if sujeta else 'se cae'}")
    mediapy.show_images(fotos, width=260)''', [
    '''    return peso / (2 * roce)'''],
    "`peso / (2 * roce)`.",
    "Clavado, por arriba y por abajo. Date cuenta de lo caro que sale: con rozamiento 0,3 hay que apretar con cada dedo **más** de lo que pesa la cosa. Por eso los robots llevan goma en las yemas, y tú, huellas dactilares y un poco de sudor.",
    titulo="Lo mínimo para que no caiga"), md('''
Hay una regla de oro que sale del cono. Une con una línea los dos puntos donde aprietan los dedos. Si esa línea **cae dentro de los dos conos**, el agarre es bueno, y apretando más aguanta lo que quieras. Si se sale de uno, da igual cuánto aprietes: se escapa, como una pastilla de jabón. Será el tema 6.1.
'''), md('''
## 5. Y cuando ya resbala

El rozamiento no desaparece al resbalar: sigue frenando, con su tope. Lo que sobra es lo que acelera el cubo.
'''), *turno('''
Lo que arrastra es `9.81 * seno`, y lo que frena, `roce * 9.81 * coseno`. Devuelve la aceleración: la resta.
''', '''def aceleracion(grados, roce):
    s, c = np.sin(np.radians(grados)), np.cos(np.radians(grados))
    return ...

comprueba(limpio(respuesta_de(aceleracion, 90, 0.5), 2), 9.81)
if hecho(aceleracion, 30, 0.2):
    for grados, roce in [(20, 0.2), (30, 0.2), (30, 0.4)]:
        a = aceleracion(grados, roce)
        # empieza a contar cuando ya lleva 0,2 segundos bajando, así que recorre a·0,2·t + a·t²/2
        print(f"{grados} grados y rozamiento {con_coma(roce)}: acelera {con_coma(a, 2)} m/s². En 0,3 segundos baja {con_coma((a * 0.2 * 0.3 + a * 0.3 ** 2 / 2) * 100)} cm | en el simulador, {con_coma(ha_bajado(grados, roce, 0.3) * 100)}")''', [
    '''    return 9.81 * s - roce * 9.81 * c'''],
    "`9.81 * s - roce * 9.81 * c`.",
    "Tampoco aquí importa la masa. Es la caída libre de C1.1, rebajada por la inclinación y por el rozamiento.",
    titulo="Cuesta abajo"), md('''
## 6. Tres cosas que parecen mentira

1. **El peso no cambia el ángulo.** Más peso arrastra más, y también aprieta más. Empatan.
2. **El tamaño de lo que toca, tampoco.** Un ladrillo resbala igual tumbado que de pie. (Con goma blanda no se cumple del todo, y por eso los coches de carreras llevan ruedas anchas.)
3. **Cuesta más empezar que seguir.** Un armario se resiste, y cuando arranca, va mejor. En el mundo real hay dos rozamientos: el de estar quieto y el de moverse, algo menor. De esa diferencia salen los chirridos, el arco del violín y muchos terremotos.

La tercera **no la vas a ver en MuJoCo**: usa el mismo número para los dos.
'''), md('''
## 7. Lo que tiene que ver con la mano

- En P4.1 la bandeja iba a 2 grados. ¿Hasta cuánto podía inclinarla sin que se fuera el cubo? El rozamiento era 0,5: hasta 26 grados y medio.
- En P4.3 las yemas se tocaban de lado y a veces se escurrían. La flecha caía fuera del cono.
- Una **cámara** no ve el rozamiento. Pero ve si algo es mate o brillante, de metal o de cartón, y con experiencia aprenderás a **adivinarlo**. Tú lo haces: ves el suelo mojado, y pisas distinto. El ojo propone, y la yema comprueba.
'''), md('''
## 8. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| «El rozamiento vale μN» | Solo en el límite | Vale lo que haga falta, **hasta** μN |
| Apretar más porque pesa más, sin mirar el material | Con goma rompes, con hielo se cae | `peso / (2μ)` |
| Meter μ en grados | Son cosas distintas | El ángulo es el arco tangente |
| Dos dedos que no están enfrentados | La cosa sale disparada | La línea entre ellos, dentro de los conos |

## 9. Qué está simplificado

- **μ no es del material, sino de la pareja.** Goma con cristal es una cosa; goma con cristal mojado, otra.
- **La regla del cono** es de Coulomb y tiene más de doscientos años. Es una buena aproximación con cosas duras y secas, y floja con goma, piel o líquidos.
- **Los dedos reales tocan en una mancha**, que también se resiste a **girar**. Un punto, no. En la etapa 6 lo echarás de menos.
'''), md('''
## 10. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G son los de siempre.

| Orden | Qué hace |
|---|---|
| `abrir_rampa(grados, roce)` | Un mundo con la rampa y el cubo arriba |
| `angulo_de_la_rampa(roce)` | Va probando inclinaciones hasta que se va |
| `pinza(aprieta, roce)` | Dos cápsulas que aprietan un cubo. Primero lo sostiene una fuerza por debajo, y luego se quita |
| `cone="elliptic"` | Le pide a MuJoCo un cono redondo. Por defecto usa una pirámide, más rápida y menos exacta |
| `flechas[~bien]` | Las filas donde `bien` es falso |
'''), md('''
## 11. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Tangente | El seno entre el coseno: cuánto sube una cuesta por cada metro que avanza |
| Cono de rozamiento | Todas las fuerzas que un contacto aguanta sin resbalar |
| Agarre antipodal | Dos dedos enfrentados, con la línea que los une dentro de los dos conos |
| Rozamiento estático y dinámico | El de estar quieto y el de moverse |

**Sigue en P4.5.** Ya sabes cuánto hay que apretar. Falta saber **apretar eso**, ni más ni menos.
''')]
