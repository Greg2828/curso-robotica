"""El cuaderno C4.5: muelles en fila, corregir sin temblar y el golpe al llegar. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- R. Lo que usa este cuaderno: un cubo que resbala sin roce contra un tope con muelle ---
def choque(velocidad, muelle, masa=0.2, freno=0.0):
    """Un cubo llega a esa velocidad a un tope con muelle. Devuelve la fuerza más grande y lo más que se ha hundido, en metros."""
    abrir(f\'\'\'<mujoco><option gravity="0 0 0" timestep="0.0002"/><worldbody><light pos="0 0 3"/>
<body name="cubo"><joint name="cubo" type="slide" axis="1 0 0" stiffness="{muelle}" damping="{freno}"/><geom type="box" size="0.05 0.05 0.05" mass="{masa}"/></body>
</worldbody></mujoco>\'\'\', regla=False)
    datos.qvel[0] = velocidad
    fuerza, hundido = 0.0, 0.0
    for paso in range(5000):
        mujoco.mj_step(modelo, datos)
        fuerza, hundido = max(fuerza, muelle * datos.qpos[0] + freno * datos.qvel[0]), max(hundido, datos.qpos[0])
        if datos.qvel[0] <= 0:
            break
    return float(fuerza), float(hundido)

print("Taller listo.")
'''

C = [md(r'''
# C4.5 · Blando o duro

**Etapa 4, se toca. Cuaderno de ciencia.** Acompaña a P4.5.

## Qué vas a entender hoy

En P4.5 pasaron tres cosas sin explicación. El dedo duro temblaba y el blando no. El blando perdonaba los errores de sitio. Y al llegar deprisa, golpe. Las tres salen de la misma cuenta:

1. Un dedo contra una esponja son **dos muelles en fila**.
2. Corregir es **multiplicar el error** una y otra vez por el mismo número. Ese número lo decide todo.
3. Seguir algo que se mueve siempre va con **retraso**, y se puede calcular cuánto.
4. El golpe al llegar depende de lo deprisa que vas y de lo **duro** que eres.

Hay cuatro «✏ Tu turno». Calcula hora y media; el final del apartado 3 es buen sitio para parar.
'''), recuerda([
    ("¿Qué dice la ley del muelle?", "Fuerza = rigidez × milímetros (P1.5)."),
    ("¿Cómo corregía la mano su empuje?", "`empuje + ganancia * (quiero - noto)`, cien veces por segundo (P4.5)."),
    ("Bajando una cuesta a pasos, ¿qué pasa si el paso es demasiado grande?", "Te pasas del fondo, y puedes acabar cada vez más lejos (P3.3)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + CORRECTOR + EXTRA, True), md(r'''
## 2. Dos muelles en fila

El dedo es un muelle. La esponja, otro. Uno empuja al otro:

```text
   donde le mandan ◄──/\/\/\──►●◄──/\/\/\──► pared
                      dedo    yema  esponja
```

Los dos aguantan la **misma** fuerza `F`, porque si no, la yema se movería. Pero cada uno cede lo suyo: el dedo, `F / k₁` milímetros, y la esponja, `F / k₂`. En total ceden la suma. Así que el conjunto es un muelle con esta rigidez:

$$k = \frac{F}{F/k_1 + F/k_2} = \frac{1}{1/k_1 + 1/k_2}$$
'''), *turno('''
Escríbelo: uno, dividido entre la suma de los inversos.
''', '''def en_fila(k1, k2):
    return ...

comprueba(limpio(respuesta_de(en_fila, 2.0, 2.0)), 1.0)
if hecho(en_fila, 1.0, 1.0):
    print("newtons por milímetro   mesa (20)   esponja (0,2)   globo (0,08)")
    for nombre, dedo in [("dedo duro (0,63)", 0.63), ("dedo blando (0,16)", 0.16)]:
        print(f"{nombre:<22}", "        ".join(f"{con_coma(en_fila(dedo, cosa), 3):>6}" for cosa in [20, 0.2, 0.08]))''', [
    '''    return 1 / (1 / k1 + 1 / k2)'''],
    "`1 / (1 / k1 + 1 / k2)`.",
    "En una fila **manda el más blando**, y el conjunto es todavía más blando que él. Contra la mesa cuenta solo el dedo. Contra el globo, casi da igual cómo sea el dedo.",
    titulo="Quién manda en una fila"), md('''
Por eso en P4.5 el dedo duro solo dio problemas con la **mesa**: es la única que no pone nada de blandura de su parte. Y por eso los robots llevan yemas de goma: meten algo blando en la fila, para siempre y sin gastar electricidad.
'''), md(r'''
## 3. El número que lo decide todo

Vamos con la corrección. El error es lo que falta: `quiero - noto`. En cada vuelta, el empuje sube `ganancia × error` milímetros. Con rigidez `k`, eso son `k × ganancia × error` newtons más. Lo que falta ahora es:

$$\text{error nuevo} = \text{error} - k \cdot \text{ganancia} \cdot \text{error} = \text{error} \cdot (1 - k \cdot \text{ganancia})$$

Léelo despacio, porque es precioso. **Corregir es multiplicar el error por un número fijo.** Vuelta tras vuelta, siempre el mismo. Todo depende de cuánto valga:

| El número | Qué pasa |
|---|---|
| Entre 0 y 1 | El error se encoge poco a poco. Tranquilo |
| 0 | A la primera |
| Entre −1 y 0 | Cambia de lado en cada vuelta, pero se encoge. Tiembla y se calma |
| Más allá de −1 | Cambia de lado y **crece**. Se descontrola |
'''), *turno('''
Escribe el número: uno, menos la rigidez por la ganancia.
''', '''def multiplicador(rigidez, ganancia):
    return ...

comprueba(limpio(respuesta_de(multiplicador, 0.5, 3.0)), -0.5)
if hecho(multiplicador, 1.0, 1.0):
    plt.figure(figsize=(8, 3.2))
    for (ganancia, color) in [(0.5, GRIS), (1.6, AZUL), (2.8, VERDE), (3.4, ROJO)]:
        m = multiplicador(0.63, ganancia)
        errores = [m ** vuelta for vuelta in range(16)]
        plt.plot(errores, "o-", color=color, markersize=4, linewidth=1.2, label=f"ganancia {con_coma(ganancia)}: se multiplica por {con_coma(m, 2)}")
    plt.ylim(-3, 3)
    plt.xlabel("vueltas")
    plt.ylabel("error (newtons)")
    plt.legend(fontsize=8)
    plt.show()
    print("Con el dedo duro contra la mesa, el límite sería una ganancia de", con_coma(2 / 0.63), "| con el blando,", con_coma(2 / 0.16))''', [
    '''    return 1 - rigidez * ganancia'''],
    "`1 - rigidez * ganancia`.",
    "Solo importa el **producto**. Un dedo cuatro veces más blando admite una ganancia cuatro veces mayor. Blando y atento, o duro y lento: tú eliges el reparto.",
    titulo="Multiplicar el error"), md('''
Es la misma historia de la bajada de P3.3, con el paso demasiado grande. No es casualidad: corregir la fuerza **es** bajar una cuesta.

### Y sin embargo, no cuadra

Con el dedo duro, la cuenta dice que hasta una ganancia de 3,2 no debería descontrolarse. En P4.5 ya temblaba con **1**. ¿Quién miente?

La cuenta supone que la orden se cumple **al instante**. Pero el dedo pesa y tiene freno: tarda unas centésimas en llegar. Cuando la mano mide, el dedo todavía va de camino, y ella corrige **otra vez** lo que ya estaba corrigiendo.
'''), *turno('''
Vamos a añadir ese retraso. El error de ahora no lo arregla la corrección que acabas de pedir, sino la que pediste hace `retraso` vueltas.

`errores` es la lista de los errores hasta ahora. Escribe el siguiente: el último, `errores[-1]`, menos `k_por_g` por el de hace `retraso` vueltas, `errores[-1 - retraso]`.
''', '''def siguiente(errores, k_por_g, retraso):
    return ...

comprueba(limpio(respuesta_de(siguiente, [1.0, 0.8, 0.6], 0.5, 2)), 0.1)
if hecho(siguiente, [1.0, 1.0], 0.5, 1):
    def acaba_en(k_por_g, retraso):
        errores = [1.0] * (retraso + 1)
        for vuelta in range(400):
            errores.append(siguiente(errores, k_por_g, retraso))
        return max(abs(e) for e in errores[-20:])
    for retraso in range(5):
        aguanta = [x for x in np.arange(0.01, 2.5, 0.01) if acaba_en(x, retraso) < 1]
        print(f"Con {retraso} centésimas de retraso, rigidez × ganancia puede llegar a {con_coma(max(aguanta), 2)} → con el dedo duro, ganancia {con_coma(max(aguanta) / 0.63)}")''', [
    '''    return errores[-1] - k_por_g * errores[-1 - retraso]'''],
    "`errores[-1] - k_por_g * errores[-1 - retraso]`.",
    "**El retraso se come la ganancia.** Con dos centésimas, el límite ya no es 3,2, sino 1. Ahí estaba el temblor. Es la ducha del hotel: giras el grifo, no pasa nada, giras más… y te quemas.",
    titulo="Corregir con retraso"), md('''
> **Para recordar:** lo que hace temblar a un robot casi nunca es la falta de fuerza. Es la **prisa** junto con el **retraso**.

Por eso los robots industriales corrigen 1.000 veces por segundo o más, y no cien. Será el tema 14.5.

**Buen sitio para parar.**
'''), md(r'''
## 4. Siempre un poco por detrás

Cuando la balda se movía, la fuerza no era 1 exacto: bailaba entre 0,92 y 1,08. No es temblor. Es que, para que el empuje **suba**, tiene que haber error. Sin error, no hay corrección.

¿Cuánto? Si la balda sube a `v` milímetros por segundo, el empuje tiene que subir a la misma velocidad. Cada segundo hay 100 correcciones de `ganancia × error`:

$$v = 100 \cdot \text{ganancia} \cdot \text{error} \;\;\Rightarrow\;\; \text{error} = \frac{v}{100 \cdot \text{ganancia}}$$
'''), code('''mas_deprisa = 3 * 2 * np.pi / 3                                          # la ola de P4.5: 3 mm de alto, una cada 3 segundos
print("Lo más deprisa que va la balda:", con_coma(mas_deprisa), "mm por segundo")
print("Error que le toca, con ganancia 1:", con_coma(mas_deprisa / 100, 3), "newtons")'''), md('''
Seis centésimas. Más el temblor del sensor y el roce de las articulaciones, son las ocho que viste. Y fíjate en qué **no** aparece en la fórmula: la rigidez. Da lo mismo la mesa que el globo. En la gráfica de P4.5, las tres líneas iban juntas.
'''), md(r'''
## 5. El golpe

Un cubo llega a un muelle con velocidad `v`. ¿Con cuánta fuerza le pega? En C1.5 viste que un muelle y una masa dibujan una onda, y que su ritmo es la raíz de `k / m`. Lo más que se hunde es la velocidad entre ese ritmo, y la fuerza es la rigidez por lo que se hunde:

$$\text{hundido} = \frac{v}{\sqrt{k/m}} \;\;\Rightarrow\;\; \text{golpe} = k \cdot \frac{v}{\sqrt{k/m}} = v \cdot \sqrt{k \cdot m}$$
'''), *turno('''
Escribe el golpe: la velocidad, por la raíz de rigidez por masa.
''', '''def golpe(velocidad, rigidez, masa):
    return ...

comprueba(limpio(respuesta_de(golpe, 2.0, 8.0, 0.5)), 4.0)
if hecho(golpe, 1.0, 1.0, 1.0):
    for velocidad, rigidez in [(0.1, 20000), (0.05, 20000), (0.1, 200)]:
        fuerza, hundido = choque(velocidad, rigidez)
        print(f"a {con_coma(velocidad * 100, 0):>2} cm/s contra un muelle de {rigidez:>5} N/m: la cuenta dice {con_coma(golpe(velocidad, rigidez, 0.2), 2)} N | el simulador, {con_coma(fuerza, 2)} N, y se hunde {con_coma(hundido * 1000, 2)} mm")''', [
    '''    return velocidad * np.sqrt(rigidez * masa)'''],
    "`velocidad * np.sqrt(rigidez * masa)`.",
    "A mitad de velocidad, mitad de golpe. Y cien veces más blando, **diez** veces menos golpe, por la raíz. Frenar siempre funciona; ablandar también, y además se nota después.",
    titulo="Cuánto pega"), md('''
De ahí salen el airbag, las zapatillas y las cajas con bolitas de corcho: todas cambian un golpe corto y fuerte por uno largo y flojo.
'''), md('''
## 6. Las dos maneras de mandar

| | Mandar un sitio | Mandar una fuerza | Mandar cómo de blando ser (impedancia) |
|---|---|---|---|
| Eliges | Dónde | Cuánto aprietas | La relación entre los dos |
| El mundo decide | La fuerza | El sitio | Los dos |
| Va bien para | Moverse por el aire | Sujetar, pulir, seguir una superficie | **Llegar** a tocar algo que no sabes bien dónde está |
| Va mal para | Tocar cosas duras | Moverse por el aire: persigue fantasmas | Precisión, si no se corrige |

En una misma tarea se mezclan por **direcciones**. Al limpiar una mesa, mandas el sitio a lo largo de la mesa, y la fuerza hacia abajo.
'''), md('''
## 7. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Subir la ganancia para que «responda mejor» | Tiembla | Mirar rigidez × ganancia, y el retraso |
| Ajustar con la esponja y usarlo en la mesa | Con la mesa se descontrola | Ajustar siempre con lo **más duro** que vaya a tocar |
| Pensar que «blando» es «débil» | Puede empujar lo mismo | Solo necesita recorrer más milímetros |
| Fiarse solo del sensor | Un cable suelto y aprieta sin parar | Un tope que no dependa de él |

## 8. Qué está simplificado

- **El retraso** del dedo no es un número fijo de centésimas: se mueve poco a poco. Contarlo como un retraso da la idea y el orden de magnitud, no el límite exacto.
- **La rigidez del dedo** cambia con su postura. En P4.5 la recta no era del todo recta.
- **El golpe** está calculado sin freno y con una sola masa. Un dedo tiene tres trozos.
'''), md('''
## 9. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques A a G son los de siempre.

| Orden | Qué hace |
|---|---|
| `choque(velocidad, muelle)` | Un cubo sin peso ni roce, atado a un muelle. Se queda con la fuerza mayor |
| `m ** vuelta` | `m` multiplicado por sí mismo tantas veces como vueltas |
| `errores[-1 - retraso]` | Contando desde el final de la lista |
| `[1.0] * (retraso + 1)` | Una lista con ese número de unos |
'''), md('''
## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| En serie (en fila) | Dos muelles que aguantan la misma fuerza y suman lo que ceden |
| Estable | Que el error se encoge vuelta a vuelta |
| Retraso | Lo que tarda en notarse una orden |
| Error de seguimiento | Lo que siempre falta cuando la meta no para de moverse |

**Sigue en P4.6**, el último de la etapa. La mano ya siente. Ahora va a adivinar qué sentirá **antes** de tocar.
''')]
