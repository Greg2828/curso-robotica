"""El cuaderno P5.11: ensayar en la cabeza. Un modelo del mundo aprendido, cuándo no fiarse de él, y practicar imaginando. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from comun4 import TACTO
from comun5 import A_LA_VEZ, CRISTAL, MANOS, PPO, PRACTICA, SAC
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- De los seis números de la red a los milímetros, y al revés ---
def desmontar(estados):
    """De los seis números a tres sitios en milímetros: la yema, el cubo y la meta."""
    cubo = estados[:, 4:] * 40
    return cubo + estados[:, :2] * 20, cubo, cubo + estados[:, 2:4] * 20

def montar(yema, cubo, meta):
    """Lo contrario: de los tres sitios a los seis números."""
    return torch.cat([(yema - cubo) / 20, (meta - cubo) / 20, cubo / 40], dim=1)

def metas_al_azar(cuantas):
    """Metas donde se suelen poner: delante, a un lado o a otro."""
    return torch.stack([torch.rand(cuantas) * 12 + 12, torch.rand(cuantas) * 24 - 12], dim=1)

class Adivinas:
    """Tres redes que miran la yema respecto al cubo y la decisión, y adivinan cuántos milímetros se moverá el cubo."""
    def __init__(self, cuantas=3):
        self.redes = [red_de(4, 2) for _ in range(cuantas)]
        self.pasos = [torch.optim.Adam(red.parameters(), lr=0.002) for red in self.redes]

    def dicen(self, estados, acciones):
        """Lo que dice cada una: tres tablas de tantas filas como situaciones, en milímetros."""
        with torch.no_grad():
            return torch.stack([red(torch.cat([estados[:, :2], acciones], dim=1)) for red in self.redes]) * 8

    def estudiar(self, memoria, veces=4):
        """Cada una repasa por su cuenta puñados distintos de recuerdos de verdad."""
        for red, paso in zip(self.redes, self.pasos):
            for vez in range(veces):
                vio, hizo, _, luego = memoria.sacar(256)
                se_movio = (luego[:, 4:] - vio[:, 4:]) * 40
                paso.zero_grad()
                ((red(torch.cat([vio[:, :2], hizo], dim=1)) - se_movio / 8) ** 2).mean().backward()
                paso.step()

def aciertos(decidir, semilla=999):
    """De 200 intentos nuevos, en cuántos queda el cubo a menos de 1 cm."""
    return int((examen(decidir, 200, semilla) < 10).sum())

print("Taller listo. SAC, el de P5.7, ya está montado.")
'''

P = [md(r'''
# P5.11 · Ensayar en la cabeza

**Etapa 5, mueve cosas. Cuaderno de práctica.** Va después de C5.10. Es el último de la etapa.

## Qué vas a hacer hoy

Antes de tirar un penalti, un futbolista lo tira diez veces **sin moverse**. Cierra los ojos, da la carrera y ve salir el balón. Eso entrena. Y no cansa, no gasta botas y no hace falta campo.

La mano de P5.7 aprovechaba cada intento muchas veces. Pero solo repasaba lo que **había pasado**. Hoy aprende a preguntarse por lo que **podría haber pasado**:

1. «¿Y si la meta hubiera estado allí?»
2. «¿Y si hubiera movido el dedo hacia el otro lado?»
3. Y la más importante: «¿**me puedo fiar** de lo que me estoy imaginando?»

Con eso aprenderá lo mismo que en P5.7 con **la mitad** de intentos de verdad.

Hay cuatro «✏ Tu turno». Calcula dos horas; el final del apartado 4 es un buen sitio para parar.
'''), recuerda([
    ("¿Qué guarda la memoria de SAC?", "Lo que vio, lo que hizo, el premio y lo que vio después (P5.7)."),
    ("¿Qué adivinaba la red de la mano curiosa?", "Cuántos milímetros se movería el cubo, sabiendo dónde está la yema y hacia dónde va (P5.9)."),
    ("¿Cómo se sabía si algo no se sabe *todavía*?", "Preguntando a varias adivinas: si no se ponen de acuerdo, es que falta práctica (P5.9)."),
    ("¿Por qué no se puede trampear el premio de los centímetros?", "Porque es una subida: lo que se gana al ir se devuelve al volver (C5.10)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + TACTO + CORRECTOR + CRISTAL + MANOS + PRACTICA + PPO + A_LA_VEZ + SAC + EXTRA, True), md('''
## 2. «¿Y si la meta hubiera estado allí?»

Un recuerdo de verdad: el dedo empujó, y el cubo se fue 6 milímetros a la izquierda. La meta estaba a la derecha. Mal: premio negativo. Se guarda como un fracaso.

Pero piénsalo. Si la meta hubiera estado **a la izquierda**, habría sido un acierto. ¿Y habría pasado lo mismo con el cubo? Exactamente lo mismo: el cubo no sabe dónde está la meta. La meta solo existe en tu cabeza.

Así que de cada recuerdo salen miles, gratis, cambiando la meta. Lo único que hay que rehacer es el premio.
'''), *turno('''
Escribe el premio con la meta cambiada: los milímetros que faltaban antes, menos los que faltan después, entre 10 (para que salgan centímetros). `lejos(uno, otro)` da las distancias, fila a fila.
''', '''def lejos(uno, otro):
    return (uno - otro).norm(dim=1)

def premio_con_otra_meta(cubo_antes, cubo_despues, otra_meta):
    return ...

prueba = [torch.tensor([[0.0, 0.0]]), torch.tensor([[0.0, 6.0]]), torch.tensor([[0.0, 20.0]])]
comprueba(limpio(float(respuesta_de(premio_con_otra_meta, *prueba))) if hecho(premio_con_otra_meta, *prueba) else Ellipsis, 0.6)
listo_1 = hecho(premio_con_otra_meta, *prueba)''', [
    '''    return (lejos(cubo_antes, otra_meta) - lejos(cubo_despues, otra_meta)) / 10'''],
    "`(lejos(cubo_antes, otra_meta) - lejos(cubo_despues, otra_meta)) / 10`.",
    "El cubo se movió 6 milímetros hacia una meta que nunca estuvo ahí, y eso habría valido 0,6. No te has inventado nada del mundo: el movimiento es de verdad. Por eso este ensayo **no puede engañar**.",
    titulo="Rehacer el premio"), md('''
## 3. «¿Y si hubiera movido el dedo hacia el otro lado?»

Esto ya es otra cosa. Aquí sí hay que inventarse qué habría hecho el cubo. Para eso está la red que adivina, la de P5.9. A una red así se la llama **modelo del mundo**: contesta «¿qué pasará si hago esto?» sin hacerlo.

Primero, a practicar un poco de verdad: 128 intentos moviéndose casi al azar. De ellos aprenden tres adivinas, cada una por su cuenta.
'''), *turno('''
Dada la situación (`yema`, `cubo`) y la decisión, imagina dónde estarán los dos después. La yema es fácil, porque la mueve ella: `yema + PASO * accion`, y sin salirse de la mesa. Te falta **el cubo**: estaba en `cubo`, y la adivina dice que se mueve `dice`.
''', '''def imaginar(yema, cubo, accion, dice):
    """Dónde estarán la yema y el cubo después de esa decisión."""
    yema_despues = (yema + PASO * accion).clamp(-CAMPO, CAMPO)
    cubo_despues = ...
    return yema_despues, cubo_despues

prueba = imaginar(torch.tensor([[-15.0, 0.0]]), torch.tensor([[0.0, 0.0]]), torch.tensor([[1.0, 0.0]]), torch.tensor([[3.0, -1.0]]))
comprueba([numeros(prueba[0][0].numpy()), numeros(prueba[1][0].numpy())] if type(prueba[1]) is torch.Tensor else Ellipsis, [[-7.0, 0.0], [3.0, -1.0]])
listo_2 = listo_1 and type(prueba[1]) is torch.Tensor
if listo_2:
    def practicar_de_verdad(manos, memoria, decidir, intentos):
        """Tantas tandas de 32 intentos, guardándolo todo en la memoria."""
        for tanda in range(intentos // 32):
            manos.empezar(range(32))
            for paso in range(DECISIONES):
                estado = manos.estado()
                accion = decidir(estado)
                premio = manos.mover(accion)
                memoria.guardar(estado, accion, premio, manos.estado())

    torch.manual_seed(511)
    manos, memoria, adivinas = Manos(32, 511), Memoria(), Adivinas()
    practicar_de_verdad(manos, memoria, lambda estados: manos.azar.uniform(-1, 1, (32, 2)).astype(np.float32), 128)
    adivinas.estudiar(memoria, 1500)
    nuevos = Memoria()                                       # otros 128 intentos, para examinarlas
    practicar_de_verdad(manos, nuevos, lambda estados: manos.azar.uniform(-1, 1, (32, 2)).astype(np.float32), 128)
    vio, hizo, _, luego = [tabla[:nuevos.guardados] for tabla in nuevos.tablas]
    se_movio = (luego[:, 4:] - vio[:, 4:]) * 40
    dicen = adivinas.dicen(vio, hizo)
    fallo, movido = lejos(dicen.mean(dim=0), se_movio).numpy(), se_movio.norm(dim=1).numpy()
    print(f"Cuando el cubo no se mueve, fallan {con_coma(fallo[movido < 0.3].mean())} mm de media")
    print(f"Cuando se mueve, se mueve {con_coma(movido[movido > 0.3].mean())} mm de media, y fallan {con_coma(fallo[movido > 0.3].mean())}")''', [
    '''    cubo_despues = cubo + dice'''],
    "`cubo + dice`.",
    "Cuando el dedo está lejos del cubo, aciertan de sobra: no pasa nada, y lo saben. Pero cuando el cubo se mueve, fallan **casi tanto como lo que se mueve**. Eso no es imaginar. Eso es adivinar a voleo.",
    titulo="Un paso con los ojos cerrados"), md('''
¿Son malas las adivinas? En parte: han visto muy pocos empujones. Pero el cubo tampoco ayuda. Piensa en una pastilla de jabón mojada. Si la empujas por detrás, va hacia delante. Si la pisas por un borde, sale disparada, y nadie sabe hacia dónde. Con el cubo pasa igual: moviéndose al azar, el dedo lo pellizca contra la mesa a menudo, y a veces salta varios centímetros de golpe.

Así que la red a ratos sabe y a ratos no. Lo que nos falta es que **avise**.
'''), md('''
## 4. ¿Me puedo fiar?

Un ensayo equivocado es peor que no ensayar: la mano practicaría, con todo su empeño, un mundo que no existe. Lo que hace falta es que la imaginación venga con un aviso: «esto lo tengo claro», «esto me lo estoy inventando».

Ya sabes cómo se consigue. Hay tres adivinas. Si las tres dicen lo mismo, seguramente es así. Si cada una dice una cosa, nadie sabe nada.
'''), *turno('''
`dicen` tiene lo de las tres: adivinas × situaciones × 2. La duda es lo que se desvían entre sí, `dicen.std(dim=0)`, y para juntar los dos números de cada situación, `.norm(dim=1)`: Pitágoras otra vez. Sale en milímetros.
''', '''def duda(dicen):
    return ...

prueba = torch.tensor([[[0.0, 0.0], [1.0, 1.0]], [[2.0, 0.0], [1.0, 1.0]]])
comprueba(numeros(respuesta_de(duda, prueba).numpy()) if hecho(duda, prueba) else Ellipsis, [1.414, 0.0])
listo_3 = listo_2 and hecho(duda, prueba)
if listo_3:
    dudas = duda(dicen).numpy()
    tramos = [(0, 0.25), (0.25, 0.5), (0.5, 1), (1, 2), (2, 4), (4, 99)]
    medias = [fallo[(dudas >= desde) & (dudas < hasta)].mean() for desde, hasta in tramos]
    cuantas = [((dudas >= desde) & (dudas < hasta)).mean() for desde, hasta in tramos]
    plt.figure(figsize=(7, 3))
    plt.bar([f"{con_coma(desde, 2)} a {con_coma(hasta, 2)}" if hasta < 99 else "más de 4" for desde, hasta in tramos], medias, color=[VERDE] * 3 + [ROJO] * 3)
    plt.xlabel("lo que dudan (mm)")
    plt.ylabel("lo que fallan de verdad (mm)")
    for puesto, (media, parte) in enumerate(zip(medias, cuantas)):
        plt.text(puesto, media, f"{round(100 * parte)} de cada 100", ha="center", va="bottom", fontsize=8)
    plt.show()''', [
    '''    return dicen.std(dim=0).norm(dim=1)'''],
    "`dicen.std(dim=0).norm(dim=1)`.",
    "Mira la escalera: cuanto más dudan, más fallan. Y lo mejor está en los números de encima. En más de 80 de cada 100 situaciones dudan menos de 1 milímetro, y ahí fallan poquísimo. Todo lo malo está en las otras. La red no ha mejorado nada, pero ahora sabes cuándo creerla.",
    titulo="Tres opiniones y una duda"), md('''
> **Para recordar:** imaginar es fácil. Lo que vale es saber **cuándo no hacerse caso**.

**Buen sitio para parar.**
'''), md('''
## 5. Montarlo

Es SAC con un paso más. Antes de cada repaso, la mitad de los recuerdos se **retocan**:

```text
  un puñado de 128 recuerdos de verdad
     ├── 64 se quedan como están
     ├── 32: «¿y si la meta hubiera estado allí?»              (no puede fallar)
     └── 32: lo mismo, y además «¿y si hubiera hecho otra cosa?»
              └── solo si las adivinas dudan menos de 1 milímetro
```

La «otra cosa» no es cualquiera: es lo que la mano haría **ahora**, con lo que sabe hoy. Ensaya sus ideas nuevas en situaciones viejas.

Y un detalle más. En P5.7 la que puntúa tenía una **copia lenta**, para no dar bandazos. Hoy la tiene también la que hace: practica la nerviosa, y al examen va la **serena**. Cambia muy poco a poco, así que un mal repaso de última hora no la estropea.
'''), *turno('''
Falta decidir en cuáles se fía. `dudas` es una lista con la duda de cada ensayo, en milímetros, y `FIARSE` es el tope. Escribe la comparación: sale una lista de verdaderos y falsos.
''', '''FIARSE = 1.0

def me_fio(dudas):
    return ...

comprueba(respuesta_de(me_fio, torch.tensor([0.2, 3.0])).tolist() if hecho(me_fio, torch.tensor([0.2, 3.0])) else Ellipsis, [True, False])
listo = listo_3 and hecho(me_fio, torch.tensor([0.2, 3.0]))

def ensayar(recuerdos, hace, adivinas, otra_meta=True, otra_accion=True):
    """Retoca la mitad de los recuerdos: les cambia la meta y, si se fía, también lo que hizo."""
    vio, hizo, gano, luego = [tabla.clone() for tabla in recuerdos]
    yema, cubo, _ = desmontar(vio[:64])
    yema_luego, cubo_luego, _ = desmontar(luego[:64])
    if otra_accion:
        with torch.no_grad():
            haria = actuar(hace, vio[:32])[0]
        dicen = adivinas.dicen(vio[:32], haria)
        una = dicen[torch.randint(0, len(dicen), (32,)), torch.arange(32)]           # a cada ensayo le contesta una adivina, a suertes
        yema_imaginada, cubo_imaginado = imaginar(yema[:32], cubo[:32], haria, una)
        vale = me_fio(duda(dicen))
        hizo[:32][vale] = haria[vale]
        yema_luego[:32][vale], cubo_luego[:32][vale] = yema_imaginada[vale], cubo_imaginado[vale]
    meta = metas_al_azar(64) if otra_meta else desmontar(vio[:64])[2]
    vio[:64], luego[:64] = montar(yema, cubo, meta), montar(yema_luego, cubo_luego, meta)
    gano[:64, 0] = premio_con_otra_meta(cubo, cubo_luego, meta)
    return vio, hizo, gano, luego

def aprender(semilla, tandas=12, ensaya=True, repasos=16, examinar=(), **como):
    """SAC, con o sin ensayo. Devuelve la que hace, las adivinas y los aciertos en las tandas que se pidan."""
    aprendiz, adivinas, manos, memoria, curva = AprendizSac(semilla), Adivinas(), Manos(32, semilla), Memoria(), []
    for tanda in range(tandas):
        manos.empezar(range(32))
        for paso in range(DECISIONES):
            estado = manos.estado()
            accion = aprendiz.atreverse(estado)
            premio = manos.mover(accion)
            memoria.guardar(estado, accion, premio, manos.estado())
            if ensaya and tanda >= 1:
                adivinas.estudiar(memoria)
            for repaso in range(repasos if tanda >= 2 else 0):
                recuerdos = memoria.sacar(128)
                aprendiz.repasar(*(ensayar(recuerdos, aprendiz.hace, adivinas, **como) if ensaya else recuerdos))
        if tanda + 1 in examinar:
            curva.append(aciertos(politica_sac(aprendiz.serena)))
    return aprendiz.serena, adivinas, curva

if listo:
    empieza, mirar_en = time.time(), (4, 6, 8, 10, 12)
    casos = [(semilla, ensaya) for ensaya in [False, True] for semilla in [1, 2]]
    salidas = a_la_vez(lambda semilla, ensaya: aprender(semilla, ensaya=ensaya, examinar=mirar_en), casos)
    curvas = [curva for _, _, curva in salidas]
    print(f"Cuatro aprendizajes de 384 intentos en {round(time.time() - empieza)} segundos")
    plt.figure(figsize=(7, 3.2))
    for (semilla, ensaya), curva in zip(casos, curvas):
        plt.plot(32 * np.array(mirar_en), curva, "o-", color=VERDE if ensaya else GRIS, linewidth=2, label=("ensayando" if ensaya else "sin ensayar") if semilla == 1 else None)
        print("Ensayando:  " if ensaya else "Sin ensayar:", f"semilla {semilla}, aciertos de 200: {curva}")
    plt.axhline(160, linestyle="--", color=AZUL, label="la marca: 8 de cada 10")
    plt.xlabel("intentos de verdad")
    plt.ylabel("aciertos de 200")
    plt.legend(fontsize=8)
    plt.show()''', [
    '''    return dudas < FIARSE'''],
    "`dudas < FIARSE`.",
    "Las cuatro empiezan igual de torpes. Las que ensayan llegan arriba y se quedan. Las otras pueden llegar también, pero alguna se cae a mitad de camino y tiene que volver a subir. Y lo único que cambia son los recuerdos retocados: los intentos **de verdad** son los mismos.",
    titulo="Solo lo que tengo claro"), md('''
## 6. ¿Qué pieza hace el trabajo?

Dos semillas son una anécdota. Preparando el cuaderno lo repetí con seis, quitando piezas. Aciertos de 200 con **320 intentos** de verdad, y examinando a la nerviosa, sin la copia serena:

| Qué retoca | Seis semillas | Media |
|---|---|---|
| Nada: SAC de P5.7 | 154, 1, 156, 158, 142, 143 | 126 |
| Solo la meta | 177, 178, 166, 149, 172, 168 | **168** |
| La meta y la acción, sin mirar la duda | 137, 140, 169, 177, 162, 173 | 160 |
| La meta y la acción, si la duda es pequeña | 136, 159, 174, 151, 188, 184 | 165 |

Hay que leerlo con honradez. **Cambiar la meta** ayuda mucho, y nunca deja a una mano tirada, como le pasó a la semilla 1. **Imaginar otra acción** no añade nada que se pueda medir: 165 y 168 es un empate, y con seis semillas la diferencia entre fiarse de todo y fiarse con cuidado tampoco se distingue.

¿Entonces la red que imagina sobra? Aquí, casi. Un cubo sobre una mesa se deja practicar mucho y barato, y con cambiar la meta ya salen situaciones de sobra. Donde un modelo del mundo se gana el sueldo es donde probar es caro o peligroso. Pero la lección buena es otra: el ensayo que **no puede fallar** ha dado casi todo el beneficio. Antes de montar algo complicado, busca qué se puede saber gratis.
'''), md('''
## 7. Lo que ve la mano
'''), code('''if listo:
    hace, adivinas = salidas[-1][:2]                         # la última que aprendió ensayando
    finales, esperaba, vio_que = [], [], []
    for semilla in range(40):
        azar = np.random.default_rng(semilla)
        cubo, meta = repartir(azar)
        poner(cubo, meta, SALIDA)
        visto = cubo_en_la_foto()
        for paso in range(DECISIONES):
            estado = np.concatenate([(mesa.yema - visto) / 20, (mesa.meta - visto) / 20, visto / 40]).astype(np.float32)
            accion = politica_sac(hace)(estado[None])
            dice = adivinas.dicen(torch.from_numpy(estado[None]), torch.from_numpy(accion))
            mover_yema(PASO * accion[0], azar)
            ahora = cubo_en_la_foto()
            esperaba.append(visto + dice.mean(dim=0)[0].numpy())
            vio_que.append((ahora, visto, duda(dice)[0].item()))
            visto = ahora
        finales.append(distancia(mesa.cubo, mesa.meta))
    ahora, antes, dudas = [np.array(cosa) for cosa in zip(*vio_que)]
    fallo, se_mueve = np.linalg.norm(np.array(esperaba) - ahora, axis=1), np.linalg.norm(ahora - antes, axis=1) > 1
    print(f"Decidiendo con el ojo: a menos de 1 cm, {(np.array(finales) < 10).sum()} de 40")
    print(f"En los empujones, la foto siguiente se parece a la imaginada con {con_coma(fallo[se_mueve & (dudas < 1)].mean())} mm de fallo si lo tenía claro, y {con_coma(fallo[se_mueve & (dudas >= 1)].mean())} si dudaba")
    print(f"En esos empujones, el cubo se movía {con_coma(np.linalg.norm(ahora - antes, axis=1)[se_mueve].mean())} mm de media")'''), md('''
Decidiendo con el ojo sigue empujando bien. Y fíjate en la segunda línea, que es nueva: por primera vez comparamos la foto que la mano **se esperaba** con la que le llega.

En los empujones se equivoca en unos 4 milímetros, cuando el cubo se mueve algo más de 5. Es mejor que nada, y no es para presumir. Y aquí la duda distingue poco. Sirve para avisar de las situaciones raras, y empujando bien casi no pasa por ninguna.
'''), md('''
## 8. La mente del robot

Nunca habíamos podido mirar esto: lo que la mano **cree que pasará**. Le preguntamos por el mismo empujón, hacia delante, con el dedo en cada sitio alrededor del cubo.
'''), code('''if listo:
    lados = np.arange(-30, 31, 2.0)
    sitios = np.array([(delante, lado) for delante in lados for lado in lados], np.float32)
    de_verdad = np.full(len(sitios), np.nan)
    for i, sitio in enumerate(sitios):
        poner([0, 0], [20, 0], sitio)
        mover_yema([0, 0])
        if max(abs(sitio)) > 12 and np.linalg.norm(mesa.cubo) < 0.5:                  # si el cubo salta con el dedo quieto, es que ahí no cabe el dedo
            poner([0, 0], [20, 0], sitio)
            mover_yema([PASO, 0])
            de_verdad[i] = np.linalg.norm(mesa.cubo)
    fuera, donde = ~np.isnan(de_verdad), torch.from_numpy(sitios)
    empujon = torch.tensor([[1.0, 0.0]]).repeat(len(sitios), 1)
    dicen = adivinas.dicen(montar(donde, torch.zeros_like(donde), torch.zeros_like(donde)), empujon)
    fig, cuadros = plt.subplots(1, 3, figsize=(13, 3.8))
    for cuadro, valores, titulo, mapa in [(cuadros[0], de_verdad, "lo que se mueve el cubo de verdad", "Greens"),
                                          (cuadros[1], dicen.mean(dim=0).norm(dim=1).numpy(), "lo que ella imagina", "Greens"),
                                          (cuadros[2], duda(dicen).numpy(), "lo que duda", "Reds")]:
        dibujo = cuadro.imshow(np.where(fuera, valores, np.nan).reshape(31, 31)[::-1, ::-1], extent=(31, -31, -31, 31), cmap=mapa, vmin=0, vmax=10 if mapa == "Greens" else 4)
        fig.colorbar(dibujo, ax=cuadro, fraction=0.045, label="mm")
        cuadro.add_patch(plt.Rectangle((-10, -10), 20, 20, fill=False, color=AZUL, linewidth=2))
        cuadro.set_title(titulo, fontsize=10)
        cuadro.set_xlabel("el dedo, de lado (mm)")
        cuadro.grid(False)
    cuadros[0].set_ylabel("el dedo, de atrás adelante (mm)")
    plt.tight_layout()
    plt.show()'''), md('''
En blanco, los sitios donde el dedo no cabe, porque pisaría el cubo.

- **De verdad**, el cubo solo se mueve si el dedo está detrás. En las dos esquinas es donde más salta.
- **Lo que imagina** es más oscuro justo detrás, que es donde trabaja. Pero a los lados y delante también cree que se movería un poco, y no es cierto. Es una idea del mundo **borrosa**: sabe que cerca del cubo pasan cosas.
- **La duda** es pequeña detrás, donde ha empujado cientos de veces, y grande delante y a un lado, donde casi nunca ha estado. No sabe lo que pasa allí. Pero **sabe que no lo sabe**, y eso no lo tenía ninguna de sus redes anteriores.
'''), md('''
## 9. Dónde está el aprendizaje

Ahora hay cuatro sitios: la memoria, la que puntúa, la que hace y las tres que imaginan. Son dos clases de saber muy distintas, las de P5.4. **Qué conviene** depende de la meta. **Qué pasará** no depende de nada que tú quieras. Si mañana le cambias la tarea, lo primero hay que rehacerlo entero, y lo segundo se aprovecha tal cual.

**Con un cerebro.** Cuando imaginas que mueves la mano, se activan buena parte de las zonas que la mueven de verdad. Y ensayar mentalmente mejora los movimientos: menos que practicar de verdad, y más que no hacer nada. Lo que mejor funciona es mezclar las dos cosas, que es justo lo que has montado.

**Dónde falla la comparación.** Tú puedes imaginar un partido entero. Nuestra mano solo imagina **un paso** de 40 milésimas. ¿Por qué no más? Es la pregunta de C5.11.

### Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| El modelo del mundo | En la etapa 7, para objetos que no se pueden romper cien veces |
| Cambiar la meta de un recuerdo | En 9.4, una sola red para muchas metas |
| La duda | En 7.8, tocar justo donde menos se sabe; y en la 15, parar antes de hacer una tontería |
| Mezclar ensayo y práctica | En los robots que aprenden a andar en una hora de práctica real |
'''), md('''
## 10. Hito 5.11

**La mitad de intentos de verdad que en P5.7.** Allí hacían falta 800 para pasar de 160 aciertos de 200. Una mano nueva, ensayando, tiene que llegar con **384**. Con tres semillas que no has visto, y cuenta la media de las tres.

Antes, tres comprobaciones: que tu premio con otra meta coincide con el de verdad cuando la meta **no** se cambia, que la duda avisa, y que no avisa cuando las tres adivinas están de acuerdo.
'''), code('''fallos = 0
if not listo:
    print("Faltan ejercicios por hacer: repasa los apartados 2 a 5")
    fallos = 1
else:
    vio, hizo, gano, luego = [tabla[:nuevos.guardados] for tabla in nuevos.tablas]
    _, cubo, meta = desmontar(vio)
    diferencia = (premio_con_otra_meta(cubo, desmontar(luego)[1], meta) - gano[:, 0]).abs().max().item()
    print(f"Tu premio y el de verdad se diferencian, como mucho, en {con_coma(diferencia, 4)} cm", "" if diferencia < 0.001 else "  ← mal")
    fallos = fallos + (diferencia >= 0.001)
    dicen = adivinas.dicen(vio, hizo)
    fallan, claras = lejos(dicen.mean(dim=0), desmontar(luego)[1] - cubo), me_fio(duda(dicen))
    veces = (fallan[~claras].mean() / fallan[claras].mean()).item()
    print(f"Cuando no se fía, el fallo es {con_coma(veces)} veces mayor que cuando se fía (hacen falta 3)", "" if veces >= 3 else "  ← mal")
    fallos = fallos + (not veces >= 3)
    de_acuerdo = duda(torch.full((3, 4, 2), 5.0)).max().item()
    print(f"Si las tres dicen «se mueve 5 milímetros», la duda es {con_coma(de_acuerdo)} (tiene que ser 0)", "" if de_acuerdo < 0.001 else "  ← mal")
    fallos = fallos + (not de_acuerdo < 0.001)
    curvas = [curva[0] for _, _, curva in a_la_vez(lambda semilla: aprender(semilla, examinar=(12,)), [(5111,), (5112,), (5113,)])]
    media = np.mean(curvas)
    print(f"Con 384 intentos de verdad: {curvas}, de media {con_coma(media)} de 200 (hacen falta 160)", "" if media >= 160 else "  ← mal")
    fallos = fallos + (media < 160)

if fallos == 0:
    print("HITO 5.11 SUPERADO")
else:
    print("Hito sin superar:", fallos, "problema(s). Lee los avisos de arriba")'''), md('''
Has terminado la etapa 5. Mira de dónde vienes: en P5.1, la mano pulsaba un timbre probando al azar. Ahora empuja mirando, se acuerda, siente curiosidad, sabes por qué hace trampas, y practica con los ojos cerrados. Y ninguno de sus gestos lo has escrito tú.

Las líneas que pueden despistar:

| Línea | Qué hace |
|---|---|
| `hizo[:32][vale] = haria[vale]` | De los 32 primeros, cambia solo los que tienen `vale` a verdadero |
| `dicen[torch.randint(0, 3, (32,)), torch.arange(32)]` | De cada una de las 32 filas, lo que dice una adivina elegida a suertes |
| `**como` | Recoge los ajustes sueltos que le pases, y se los da a `ensayar` |
| `~claras` | Al revés: verdadero donde era falso |
'''), md('''
## 11. Por dentro: la celda del taller

**Este apartado es de consulta: puedes saltártelo.** Lo nuevo es SAC en una pieza, y las adivinas:

| Orden | Qué hace |
|---|---|
| `AprendizSac(semilla)` y `.repasar(vio, hizo, gano, luego)` | Lo de P5.7, corrigiendo con los recuerdos que le des, sean de verdad o ensayados |
| `Adivinas(3)`, `.dicen(...)` y `.estudiar(memoria)` | Tres modelos del mundo, lo que contestan y su repaso |
| `desmontar` y `montar` | De los seis números a milímetros, y al revés |

## 12. Si algo no sale

| Qué ves | Qué pasa y qué hacer |
|---|---|
| Ensayando va peor que sin ensayar | Se está fiando de todo. Mira `me_fio` |
| La duda sale siempre cero | Las tres adivinas son la misma: cada una tiene que nacer y estudiar por su cuenta |
| Tarda mucho | Son 4.000 repasos por mano. En una Raspberry Pi 5, cerca de un minuto |

## 13. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Modelo del mundo | Una red que contesta «¿qué pasará si hago esto?» |
| Cambiar la meta de un recuerdo | Hacer como si hubieras querido otra cosa. En los libros, *hindsight relabeling* |
| Duda | Lo que se desvían entre sí varios modelos del mundo |
| Ensayar | Practicar con recuerdos retocados. En los libros, *Dyna* o aprendizaje *basado en modelo* |

**Sigue en C5.11**, el cuaderno de ciencia: por qué los sueños largos se estropean, y cuántos pasos se puede soñar.
''')]
