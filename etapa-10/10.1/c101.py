"""El cuaderno C10.1: pasar el gesto de una mano humana a la del robot: copiar ángulos, agrandar o copiar los huecos entre yemas. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO, RECTAS
from comun10 import MANO_HUMANA
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
HUECOS = []                                                  # el hueco de verdad entre índice y pulgar, en cada gesto de la persona
for gesto in GESTOS:
    yemas_persona(gesto)
    HUECOS.append(hueco_entre("persona"))

def dibuja_huecos(maneras):
    """A lo ancho, el hueco que deja la persona; a lo alto, el que deja la LEAP. Lo ideal es la raya gris."""
    plt.figure(figsize=(5.4, 4.4))
    plt.plot([0, 60], [0, 60], color=GRIS, linestyle="--", label="lo ideal: el mismo hueco")
    for nombre, (salen, color) in maneras.items():
        plt.plot(HUECOS, salen, "o-", color=color, label=nombre)
    plt.xlabel("hueco entre los dedos de la persona (mm)")
    plt.ylabel("hueco entre los dedos de la LEAP (mm)")
    plt.legend(fontsize=8)
    plt.show()

def huecos_de(posturas):
    """El hueco que deja la LEAP en cada una de esas posturas."""
    salen = []
    for postura in posturas:
        yemas_robot(postura)
        salen.append(hueco_entre("robot"))
    return salen

print("Taller listo.")
'''

C = [md(r'''
# C10.1 · Tu mano no es la suya

**Etapa 10, aprende mirando. Cuaderno de ciencia.** Acompaña a P10.1.

## Qué vas a entender hoy

En P10.1 enseñaste con un ratón: un punto que se mueve. Pero lo natural es enseñar con **la mano**. Te pones delante de una cámara, coges una moneda, y el robot hace lo mismo con la suya.

Hay un problema. Su mano no es como la tuya. Tiene cuatro dedos, son más largos y están más separados. ¿Qué significa «hacer lo mismo» con un cuerpo distinto? Vas a entender:

1. Por qué copiar los **ángulos** de tus dedos no funciona.
2. Por qué agrandar tu mano ayuda, pero no basta.
3. Qué hay que copiar entonces: los **huecos**.
4. Qué estropea la cámara, y un truco sencillo que lo arregla.

A esto se le llama **reapuntar** el gesto. En inglés, *retargeting*. Está dentro de casi todos los robots con dedos que hoy aprenden de personas.

Hay cuatro «✏ Tu turno». Calcula una hora.
'''), recuerda([
    ("¿Cómo se saca el ángulo entre dos flechas?", "Con el producto escalar: dividido entre los dos largos es el coseno (C3.6)."),
    ("¿Qué escribía la persona en P10.1, y qué ponía la máquina?", "La persona, por dónde y cuándo. La máquina, la altura, el cierre y los 22 ángulos."),
    ("¿Cómo encuentra el brazo una postura que llegue a un sitio?", "Mira cuánto falta, prueba qué cambia cada motor, y da el paso que más arregla (P8.1)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + RECTAS + CORRECTOR + MANO_HUMANA + EXTRA, True), md('''
## 2. Las dos manos, frente a frente

Hemos hecho una mano humana de palitos, con medidas de adulto. Le falta el meñique, porque la LEAP no tiene. Compáralas.
'''), code('''mediapy.show_images(retratos("persona", GESTOS[[0, 3, 6]]), titles=["persona: dedos juntos", "a 30 mm", "a 60 mm"])
yemas_robot(np.zeros(16))
trozo = lambda uno, otro: 1000 * np.linalg.norm(uno - otro)
sitio = lambda pieza: de_robot.body(pieza).xpos
medidas = {"largo del índice": (sum(HUESOS["indice"]), trozo(sitio("if_bs"), sitio("if_md")) + trozo(sitio("if_md"), sitio("if_ds")) + trozo(sitio("if_ds"), de_robot.geom("if_tip").xpos)),
           "largo del pulgar": (sum(HUESOS["pulgar"]), trozo(sitio("th_bs"), sitio("th_px")) + trozo(sitio("th_px"), sitio("th_ds")) + trozo(sitio("th_ds"), de_robot.geom("th_tip").xpos)),
           "entre dos nudillos": (22, trozo(sitio("if_bs"), sitio("mf_bs")))}
print("                      persona     LEAP     veces más")
for nombre, (de_ella, de_el) in medidas.items():
    print(f"{nombre:<20} {round(de_ella):>6} mm {round(de_el):>6} mm {con_coma(de_el / de_ella, 2):>9}")'''), md('''
**Qué acabas de ver.** Su índice es un tercio más largo que el tuyo. Su pulgar, casi igual. Y sus nudillos están al doble de distancia. No es una mano humana grande: tiene **otras proporciones**. Ninguna escala arregla las tres cosas a la vez.

## 3. Primera idea: copiar los ángulos

Es lo primero que se le ocurre a cualquiera. Los dos índices tienen tres bisagras. Si tú doblas la tuya 40 grados, que él doble la suya 40.

La cámara ve puntos: los nudillos y las yemas. El ángulo de una bisagra es el que hay entre el hueso de antes y el de después.
'''), *turno('''
`antes` y `despues` son dos flechas, una por hueso. El coseno del ángulo es su producto escalar, dividido entre los dos largos. Escríbelo: `antes @ despues / (np.linalg.norm(antes) * np.linalg.norm(despues))`.
''', '''def cuanto_dobla(antes, despues):
    coseno = ...
    return coseno if coseno is ... else float(np.degrees(np.arccos(np.clip(coseno, -1, 1))))

prueba = np.array([45.0, 0.0, 0.0]), np.array([0.0, 0.0, 26.0])
comprueba(limpio(respuesta_de(cuanto_dobla, *prueba)) if hecho(cuanto_dobla, *prueba) else Ellipsis, 90.0)
listo_1 = hecho(cuanto_dobla, *prueba)

def copiar_angulos(gesto):
    """Mide en la mano de la persona cuánto se dobla cada bisagra, y se lo manda a la misma bisagra de la LEAP."""
    yemas_persona(gesto)
    manda = np.zeros(16)
    for n, dedo in enumerate(["indice", "corazon", "anular"]):
        nudillo, medio, ultimo = np.array(NUDILLOS[dedo]), 1000 * de_persona.body(dedo + " 1").xpos, 1000 * de_persona.body(dedo + " 2").xpos
        yema = 1000 * de_persona.geom(dedo).xpos
        huesos = [medio - nudillo, ultimo - medio, yema - ultimo]
        levanta = float(np.degrees(np.arcsin(huesos[0][2] / np.linalg.norm(huesos[0]))))       # cuánto se separa el primero de la palma
        manda[4 * n:4 * n + 4] = [levanta, -gesto[4 * n], cuanto_dobla(huesos[0], huesos[1]), cuanto_dobla(huesos[1], huesos[2])]
    manda[12:] = gesto[12:]                                  # el pulgar, motor a motor
    return np.clip(manda, *TOPES.T)

if listo_1:
    con_angulos = [copiar_angulos(gesto) for gesto in GESTOS]
    mediapy.show_images(retratos("robot", [con_angulos[n] for n in [0, 3, 6]]), titles=["LEAP: la persona junta los dedos", "la persona, a 30 mm", "a 60 mm"])
    print("persona, hueco en mm:", *[f"{round(hueco):>4}" for hueco in HUECOS])
    print("LEAP, hueco en mm:   ", *[f"{round(hueco):>4}" for hueco in huecos_de(con_angulos)])
    dibuja_huecos({"copiando ángulos": (huecos_de(con_angulos), ROJO)})''', [
    '''    coseno = antes @ despues / (np.linalg.norm(antes) * np.linalg.norm(despues))'''],
    "`antes @ despues / (np.linalg.norm(antes) * np.linalg.norm(despues))`.",
    """La persona junta los dedos para coger una moneda. Los de la LEAP se quedan a **20 milímetros** uno de otro. La moneda se cae.

Y mira las fotos: el gesto **se parece mucho**. A simple vista dirías que está bien copiado. Los mismos ángulos, con huesos de otro largo, llevan las yemas a otro sitio.""",
    titulo="Cuánto se dobla"), md('''
## 4. Segunda idea: agrandar

Pues copiemos **dónde están las yemas**, y no los ángulos. Como sus dedos son más largos, primero agrandamos tu mano. Después, que la LEAP busque la postura que lleva sus yemas a esos sitios. Eso ya sabe hacerlo: es lo de P3.7 y P8.1.
'''), *turno('''
¿Por cuánto se multiplica? El índice de la LEAP mide 126 milímetros, y el de la persona, 94. Divide lo que mide el del robot entre lo que mide el de la persona.
''', '''def escala(del_robot, de_la_persona):
    return ...

comprueba(limpio(respuesta_de(escala, 126.0, 94.0), 2) if hecho(escala, 126.0, 94.0) else Ellipsis, 1.34)
listo_2 = listo_1 and hecho(escala, 126.0, 94.0)

def copiar_sitios(gesto, veces):
    """La LEAP pone sus yemas donde están las de la persona, agrandadas."""
    quiere = yemas_persona(gesto) * veces
    return acercar(lambda yemas: yemas - quiere)

if listo_2:
    con_sitios = [copiar_sitios(gesto, escala(126, 94)) for gesto in GESTOS]
    print("persona, hueco en mm:", *[f"{round(hueco):>4}" for hueco in HUECOS])
    print("LEAP, hueco en mm:   ", *[f"{round(hueco):>4}" for hueco in huecos_de(con_sitios)])
    dibuja_huecos({"copiando ángulos": (huecos_de(con_angulos), ROJO), "agrandando la mano": (huecos_de(con_sitios), AZUL)})''', [
    '''    return del_robot / de_la_persona'''],
    "`del_robot / de_la_persona`.",
    """Mucho mejor. Ahora, cuando la persona junta los dedos, los de la LEAP se tocan. Se tocan hasta de más: se aplastan 6 milímetros.

Pero mira el otro lado de la raya. Con 50 milímetros de hueco, la LEAP deja 59. Claro: hemos agrandado la mano, y **también el aire que hay dentro**. Tú rodeas una lata de 50 milímetros y la tocas. Ella, haciendo «lo mismo», la rodea sin rozarla.""",
    titulo="Cuántas veces más grande"), md(r'''
## 5. Lo que importa es el hueco

¿Para qué juntas los dedos? Para coger algo. Y las cosas miden lo mismo para ti que para el robot. Una moneda no crece porque la coja una mano más grande.

Así que lo que hay que conservar no es la forma de la mano. Es **lo que hay entre los dedos**: la flecha que va del pulgar a cada una de las otras yemas, con su largo de verdad.

```
   persona                   LEAP
    índice                   índice
      o                        O
       \   30 mm                \   30 mm      ← esto se copia tal cual
        o                        O
     pulgar                   pulgar
```

El resto de la mano, que se coloque como pueda. Le pedimos que se parezca a la tuya agrandada, pero **con poco peso**: 0,15 en vez de 1. Es la misma idea de los pesos en un error: lo importante cuenta más.
'''), *turno('''
`yemas` es una tabla con las cuatro yemas: índice, corazón, anular y pulgar, una por fila. Devuelve las tres flechas que van del pulgar a cada una de las otras: `yemas[:3] - yemas[3]`.
''', '''def flechas_desde_el_pulgar(yemas):
    return ...

prueba = np.array([[5.0, 0.0, 0.0], [6.0, 1.0, 0.0], [7.0, 2.0, 0.0], [1.0, 1.0, 1.0]])
comprueba(numeros(respuesta_de(flechas_desde_el_pulgar, prueba)) if hecho(flechas_desde_el_pulgar, prueba) else Ellipsis, [[4, -1, -1], [5, 0, -1], [6, 1, -1]])
listo_3 = listo_2 and hecho(flechas_desde_el_pulgar, prueba)
GORDAS = 26 - 16                                             # las yemas de la LEAP son más gordas: para dejar el mismo aire, los centros van 10 mm más separados

def copiar_huecos(gesto=None, ve=None):
    """La LEAP deja entre las yemas el mismo hueco que la persona. `ve`: las yemas que ha visto la cámara; si no se dice, las de verdad."""
    ve = yemas_persona(gesto) if ve is None else ve
    flechas = flechas_desde_el_pulgar(ve)
    largos = np.linalg.norm(flechas, axis=1, keepdims=True)
    quiere = flechas / largos * (largos + GORDAS)
    return acercar(lambda yemas: np.concatenate([flechas_desde_el_pulgar(yemas) - quiere, 0.15 * (yemas - 1.34 * ve)]))

if listo_3:
    con_huecos = [copiar_huecos(gesto) for gesto in GESTOS]
    mediapy.show_images(retratos("robot", [con_huecos[n] for n in [0, 3, 6]]), titles=["LEAP: la persona junta los dedos", "la persona, a 30 mm", "a 60 mm"])
    maneras = {"copiando ángulos": (huecos_de(con_angulos), ROJO), "agrandando la mano": (huecos_de(con_sitios), AZUL), "copiando los huecos": (huecos_de(con_huecos), VERDE)}
    print("persona, hueco en mm:", *[f"{round(hueco):>4}" for hueco in HUECOS])
    for nombre, (salen, _) in maneras.items():
        print(f"{nombre:<21}", *[f"{round(hueco):>4}" for hueco in salen], f"   se equivoca {con_coma(np.abs(np.array(salen) - HUECOS).mean())} mm de media")
    dibuja_huecos(maneras)''', [
    '''    return yemas[:3] - yemas[3]'''],
    "`yemas[:3] - yemas[3]`.",
    """La línea verde va casi pegada a la gris. Se equivoca **2,3 milímetros** de media, contra 5,9 agrandando y 26,5 copiando ángulos.

Al abrir mucho se queda algo corta: 54 donde la persona deja 59. Es el precio del otro deseo, el de parecerse a tu mano agrandada, que tira un poco para su lado. Cuando se piden varias cosas a la vez, ninguna sale perfecta. Los pesos deciden cuál cede.""",
    titulo="Del pulgar a los demás"), md('''
**Para recordar.** Copiar un gesto obliga a elegir **qué se conserva**. Y para elegir hay que saber para qué sirve el gesto. Si es para saludar, conserva los ángulos: importa que se parezca. Si es para coger, conserva los huecos: importa lo que hay en medio.

## 6. Lo que ve la cámara

Hasta aquí, sabíamos dónde están tus yemas. En la vida real lo dice una red que mira la foto de tu mano, y se equivoca unos milímetros en cada punto. Con los dedos separados, da igual. ¿Y al juntarlos?

Vamos a hacer 40 pinzas, con cada yema 3 milímetros mal puesta en cada dirección. ¿Cuántas cierran de verdad?

El truco que se usa es un **imán**. Si la persona tiene los dedos casi juntos, es que los quiere juntos: nadie deja 5 milímetros de aire por capricho.
'''), *turno('''
Si el hueco es menor que 12 milímetros, devuelve `-2`: juntos, y apretando un poco. Si no, déjalo como está. En una línea: `-2.0 if hueco < 12 else hueco`.
''', '''def iman(hueco):
    return ...

comprueba([limpio(respuesta_de(iman, hueco)) for hueco in [5.0, 30.0]] if hecho(iman, 5.0) else Ellipsis, [-2.0, 30.0])
listo = listo_3 and hecho(iman, 5.0)

def con_iman(ve):
    """Junta las yemas que estén casi juntas: mueve cada una por su flecha hasta dejar el hueco que dice el imán."""
    flechas, junta = flechas_desde_el_pulgar(ve), ve.copy()
    for n, flecha in enumerate(flechas):
        largo = np.linalg.norm(flecha)
        junta[n] = ve[3] + flecha / largo * (iman(largo - 16) + 16)
    return junta

if listo:
    azar = np.random.default_rng(3)
    print("hueco de la persona      sin imán se tocan      con imán se tocan")
    for n in [0, 1, 2, 3]:
        sin, con = 0, 0
        for vez in range(40):
            ve = yemas_persona(GESTOS[n]) + azar.normal(0, 3, (4, 3))
            sin += huecos_de([copiar_huecos(ve=ve)])[0] < 1
            con += huecos_de([copiar_huecos(ve=con_iman(ve))])[0] < 1
        print(f"{round(HUECOS[n]):>12} mm {sin:>20} de 40 {con:>17} de 40")''', [
    '''    return -2.0 if hueco < 12 else hueco'''],
    "`-2.0 if hueco < 12 else hueco`.",
    """Sin imán, 7 de cada 40 pinzas no llegan a tocarse. La persona juntaba los dedos de verdad, y la cámara vio un poco de aire donde no lo había. Con imán, cierran las 40.

No es gratis. Mira la segunda fila: cuando la persona deja 10 milímetros **a propósito**, el imán le cierra los dedos en 25 de 40. Con este robot no se puede enseñar a sujetar algo de 10 milímetros de grueso sin aplastarlo. El 12 es una decisión: lo que ganas en las monedas lo pierdes en los lápices.""",
    titulo="Casi juntos es juntos"), md('''
## 7. Lo que esta cuenta no cuenta

- **La fuerza.** La cámara ve dónde están tus dedos, y no cuánto aprietan. Es lo mismo que viste en P10.1: apretar no sale en la foto. Por eso el imán pide −2 milímetros, que es «querer pasarse un poco». Los guantes con sensores existen para eso.
- **El meñique.** Lo hemos tirado. Hay gestos tuyos que lo necesitan, y la LEAP no los puede hacer.
- **La cámara, de verdad.** Nuestro error de 3 milímetros es inventado, y el mismo en todas direcciones. A una cámara sola se le escapa la profundidad (P3.7), así que ahí se equivoca bastante más. Y con un dedo tapado, ni te cuento.
- **La mano humana es de palitos.** Las medidas son de un adulto cualquiera. Los siete gestos los hemos buscado con un programa, no con una persona.
- **El pulgar.** Sus bisagras no se corresponden con las tuyas. Al copiar ángulos se las hemos emparejado una a una, a ojo. Con otro emparejamiento, los números rojos cambian.

## 8. Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Decidir qué se conserva al copiar | En 10.2: la red también copia, y también puede copiar lo que no importa |
| Dar más peso a lo importante | En 10.7, al juntar varias cosas que se quieren a la vez |
| «Casi» es «sí» | En 11.1, al encajar piezas |

## 9. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Reapuntar (*retargeting*) | Pasar un gesto de un cuerpo a otro que no es igual |
| Conservar | Lo que se copia tal cual, aunque lo demás cambie |
| Imán | Regla que convierte «casi juntos» en «juntos» |

**Sigue en P10.2.** Ya tienes 50 demostraciones guardadas. Mañana, una red se las estudia. Y verás cómo un error de nada, repetido, acaba con la pieza en el suelo.
''')]
