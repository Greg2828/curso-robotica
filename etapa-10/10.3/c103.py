"""El cuaderno C10.3: por qué funciona preguntar: el caminante que vuelve, el coche que pregunta, el maestro que cambia de idea, cuándo no gana, y la factura. Lo monta generar_cuadernos.py."""
from comun3 import HECHO
from comun10 import ARRANQUE, COCHE
from cuaderno import CORRECTOR, code, md, recuerda, turno

CONDUCE = '''
# --- El coche de C10.2, ya resuelto ---
def conduce(conductor, curvas, semilla, soplo=0.05):
    """Un viaje. `conductor` mira la curva y el desvío, y dice cuánto mover el volante. Devuelve los desvíos y los volantes."""
    azar, desvios, volantes = np.random.default_rng(semilla), [0.0], []
    for curva in curvas:
        volantes.append(conductor(curva, desvios[-1]))
        desvios.append(desvios[-1] + volantes[-1] - curva + azar.normal(0, soplo))
    return np.array(desvios[:-1]), np.array(volantes)

def alumno(a, b):
    """Un conductor que hace ese caso a la curva, y ese caso al desvío."""
    return lambda curva, desvio: a * curva + b * desvio

def sin_salirse(a, b):
    """De 50 viajes por una carretera nueva, con viento, en cuántos no se tuerce más de un metro."""
    return sum(np.abs(conduce(alumno(a, b), carretera(600, 99), 100 + n)[0]).max() < 1 for n in range(50))
'''

C = [md(r'''
# C10.3 · Aprender a volver

**Etapa 10, aprende mirando. Cuaderno de ciencia.** Acompaña a P10.3.

## Qué vas a entender hoy

En P10.3 la red se puso al volante, el maestro contestó, y con los mismos minutos pasó de no acabar nunca a acabar casi siempre. ¿Qué tienen de especial esas preguntas?

Volvemos al caminante y al coche de C10.2, que son instantáneos y se entienden enteros:

1. Qué gana el caminante cuando **aprende a volver**, aunque sea despacio.
2. Por qué 600 lecciones más de un maestro perfecto no cambian nada, y 600 preguntas lo cambian todo.
3. Un maestro que acierta siempre y, aun así, **enseña mal**.
4. Cuándo preguntar **no** sirve de nada.
5. La factura: qué cuesta de verdad el tiempo del maestro.

Hay cuatro «✏ Tu turno». Calcula una hora.
'''), recuerda([
    ("Con un camino el doble de largo, ¿cuántos más pasos malos da el caminante que se pierde?", "Casi cuatro veces más (C10.2)."),
    ("¿Cuánto caso al desvío hacía el alumno del maestro perfecto?", "Cero. En las lecciones, el desvío valía siempre cero (C10.2)."),
    ("Cuando la red lleva la mano y el maestro apunta, ¿qué respuesta se guarda?", "La del maestro, aunque se haga lo que dice la red (P10.3)."),
]), md('''
## 1. Preparar el taller
'''), code(ARRANQUE.strip("\n") + "\n" + HECHO + CORRECTOR + CONDUCE + COCHE, True), md('''
## 2. El caminante aprende a volver

En C10.2 había dos caminantes en la niebla. Uno volvía al sendero en el paso siguiente. El otro, en cuanto pisaba mal una vez, ya no lo encontraba nunca.

Entre los dos hay muchos. Piensa en uno que **tarda cinco pasos** en volver. No es muy hábil, pero sabe hacerlo.

Para contar sus pasos malos llevamos un número, `fuera`: cuántos pasos le quedan fuera del sendero.
'''), *turno('''
Si acaba de pisar mal, le quedan `tarda` pasos fuera. Si no, le queda uno menos que antes, sin bajar de cero.
`tarda if pisa_mal else max(0, fuera - 1)`.
''', '''def quedan_fuera(pisa_mal, fuera, tarda):
    return ...

prueba = [(True, 0, 5), (False, 5, 5), (False, 0, 5)]
listo_1 = hecho(quedan_fuera, *prueba[0])
comprueba([respuesta_de(quedan_fuera, *una) for una in prueba] if listo_1 else Ellipsis, [5, 4, 0])
if listo_1:
    def pasos_malos(paseo, tarda):
        fuera, malos = 0, 0
        for pisa_mal in paseo:
            fuera = quedan_fuera(pisa_mal, fuera, tarda)
            malos += fuera > 0
        return malos
    azar, largos = np.random.default_rng(1), [10, 20, 40, 80]
    paseos = [azar.random((4000, pasos)) < 0.01 for pasos in largos]                     # cuatro mil paseos de cada largo; 1 despiste cada 100 pasos
    plt.figure(figsize=(5.6, 3.6))
    print("pasos del camino          " + "".join(f"{pasos:>7}" for pasos in largos))
    for nombre, tarda, color in [("vuelve enseguida", 1, AZUL), ("tarda cinco pasos", 5, VERDE), ("no vuelve nunca", 1000, ROJO)]:
        malos = [np.mean([pasos_malos(paseo, tarda) for paseo in unos]) for unos in paseos]
        print(f"{nombre:<26}" + "".join(f"{con_coma(cuantos):>7}" for cuantos in malos) + "   pasos malos")
        plt.plot(largos, malos, "o-", color=color, label=nombre)
    plt.xlabel("pasos del camino")
    plt.ylabel("pasos malos, de media")
    plt.legend()
    plt.show()''', [
    '''    return tarda if pisa_mal else max(0, fuera - 1)'''],
    "`tarda if pisa_mal else max(0, fuera - 1)`.",
    """Mira la fila de en medio de izquierda a derecha. Al doblar el camino, los pasos malos **se doblan**, más o menos. En la de abajo, casi se multiplican por cuatro.

El que tarda cinco pasos no es un gran caminante. Se despista lo mismo que los demás, y encima es lento. Pero **sabe volver**, y eso cambia la forma de la línea: de una curva que se dispara a una recta.

Esto es lo que compra DAgger. No hace que la red falle menos veces. Hace que un fallo se quede en un fallo. Lo demostraron en 2011 Stéphane Ross, Geoffrey Gordon y Drew Bagnell, con una condición que conviene recordar: que el maestro, puesto en ese sitio, **sepa volver**. Lo probaron con dos videojuegos, uno de coches y otro de Mario.""",
    titulo="Cuántos pasos le quedan fuera"), md('''
## 3. El coche pregunta

Ahora el coche. El alumno aprende dos números: cuánto caso hacer a la **curva**, y cuánto al **desvío**. El maestro perfecto va siempre por el centro, y por eso del desvío no se aprende nada.

Tenemos dinero para 600 lecciones más. Dos maneras de gastarlas:

- **Más de lo mismo.** Otras 600 del maestro, conduciendo él.
- **Preguntar.** Conduce el alumno, con viento, y se tuerce. En cada instante el maestro dice qué habría hecho él **ahí**.
'''), *turno('''
¿Qué contesta un maestro perfecto cuando el coche está torcido? Lo que pide la curva, menos lo que se ha desviado, para volver al centro: `curva - desvio`.
''', '''def contesta(curva, desvio):
    return ...

listo_2 = hecho(contesta, 0.3, 0.1)
comprueba(numeros((respuesta_de(contesta, 0.3, 0.1),)) if listo_2 else Ellipsis, [0.2])

def aprende_mas(conduce_el, contesta_el, soplo):
    """Un alumno con 600 lecciones, y dos maneras de darle otras 600. Devuelve los números de los tres: antes, con más lecciones, y preguntando."""
    unas, otras = carretera(600, 1), carretera(600, 2)
    desvio, volante = conduce(conduce_el, unas, 3, soplo)
    antes = aprende(unas, desvio, volante)
    juntas = np.concatenate([unas, otras])
    mas_desvio, mas_volante = conduce(conduce_el, otras, 4, soplo)                       # sigue conduciendo el maestro
    con_mas = aprende(juntas, np.concatenate([desvio, mas_desvio]), np.concatenate([volante, mas_volante]))
    su_desvio, _ = conduce(alumno(*antes), otras, 4)                                     # conduce el alumno, y el maestro contesta
    respuestas = np.array([contesta_el(curva, uno) for curva, uno in zip(otras, su_desvio)])
    preguntando = aprende(juntas, np.concatenate([desvio, su_desvio]), np.concatenate([volante, respuestas]))
    return {"antes: 600 lecciones": antes, "600 lecciones más": con_mas, "600 preguntas": preguntando}, desvio, su_desvio

def ensena(alumnos):
    print("                        caso a la curva   caso al desvío   viajes sin salirse")
    for nombre, (a, b) in alumnos.items():
        print(f"{nombre:<24} {con_coma(a, 2):>12} {con_coma(b, 2):>16} {sin_salirse(a, b):>17} de 50")

if listo_2:
    alumnos, del_maestro, del_alumno = aprende_mas(lambda curva, desvio: curva, contesta, 0.0)
    ensena(alumnos)
    plt.figure(figsize=(6.4, 3))
    plt.plot(del_alumno, color=ROJO, label="cuando preguntaba el alumno")
    plt.plot(del_maestro, color=GRIS, linewidth=3, label="en las lecciones del maestro")
    plt.xlabel("instantes")
    plt.ylabel("desvío (m)")
    plt.legend(fontsize=8)
    plt.show()''', [
    '''    return curva - desvio'''],
    "`curva - desvio`.",
    """El mismo maestro y las mismas 600. **Más lecciones** no cambian nada: 10 viajes de 50, igual que antes. **Preguntando**, los 50.

La gráfica dice por qué. La raya gris son los desvíos que salían en las lecciones: ninguno. La roja, los que salían mientras preguntaba el alumno: hasta metro y medio. El maestro sabía volver desde el principio. Lo que pasaba es que **nadie le había visto hacerlo**, porque nunca le hizo falta.

Fíjate en quién ha elegido los sitios de la raya roja. No han sido ni el maestro ni nosotros. Ha sido el alumno, equivocándose. Por eso son justo los que necesitaba.

En C10.2 arreglamos este mismo coche con mentiras: fingíamos que iba torcido. Allí había que inventarse los sitios y saber la respuesta. Aquí los sitios salen solos, y la respuesta la da quien sabe.""",
    titulo="Lo que contesta el maestro"), md('''
## 4. El maestro que cambia de idea

Un maestro puede acertar siempre y enseñar fatal. Nos pasó preparando P10.3, y costó encontrarlo.

El primer maestro que hicimos llevaba la pieza a la marca con una regla muy razonable: «si estoy a menos de 9 milímetros, **bajo**; si estoy más lejos, **subo** y me acerco». Él solo dejaba bien todas las piezas.

La red que le preguntaba a él llevaba la pieza hasta la marca… y se quedaba **flotando** encima, a media altura. No la dejaba nunca: 0 de 50.

¿Por qué? Una red no distingue bien 8 milímetros de 10. Para ella son la misma situación. Y en esa situación el maestro unas veces dice «baja a 86» y otras «sube a 125». Hará lo que hace siempre con respuestas que se contradicen: **la media**. Aquí la red es un ayudante sencillo que contesta la media de lo que dijo el maestro en sitios parecidos.

Se arregla cambiando al maestro, no a la red. En vez de un escalón, una **rampa**: cuanto más cerca, más bajo.
'''), *turno('''
Hasta 8 milímetros, 86 de alto. Desde ahí sube 1,5 por cada milímetro, y nunca pasa de 125: `np.clip(86 + 1.5 * (lejos - 8), 86, 125)`.
''', '''def con_rampa(lejos):
    return ...

listo_3 = hecho(con_rampa, 10.0)
comprueba([float(respuesta_de(con_rampa, uno)) for uno in [4.0, 10.0, 60.0]] if listo_3 else Ellipsis, [86.0, 89.0, 125.0])

def con_escalon(lejos):
    return np.where(lejos < 9, 86.0, 125.0)

def la_media_de_los_parecidos(preguntas, vistos, respuestas, ancho=3):
    """Lo que contestaría una red que no distingue bien unos pocos milímetros."""
    pesan = np.exp(-((preguntas[:, None] - vistos) / ancho) ** 2 / 2)
    return pesan @ respuestas / pesan.sum(axis=1)

if listo_3:
    vistos, preguntas = np.random.default_rng(3).uniform(0, 40, 400), np.linspace(0, 40, 200)
    figura, cuadros = plt.subplots(1, 2, figsize=(8.6, 3.4), sharey=True)
    for cuadro, nombre, maestro in zip(cuadros, ["escalón", "rampa"], [con_escalon, con_rampa]):
        red = la_media_de_los_parecidos(preguntas, vistos, maestro(vistos))
        print(f"{nombre:<8} a 9 mm de la marca la red manda {round(float(np.interp(9, preguntas, red)))} de alto.   Lo más que se separa del maestro: {round(np.abs(red - maestro(preguntas)).max())} mm")
        cuadro.plot(preguntas, maestro(preguntas), color=GRIS, linewidth=4, label="el maestro")
        cuadro.plot(preguntas, red, color=ROJO, label="la red")
        cuadro.set_title(nombre)
        cuadro.set_xlabel("a cuánto está de la marca (mm)")
    cuadros[0].set_ylabel("alto que manda (mm)")
    cuadros[0].legend()
    plt.show()''', [
    '''    return np.clip(86 + 1.5 * (lejos - 8), 86, 125)'''],
    "`np.clip(86 + 1.5 * (lejos - 8), 86, 125)`.",
    """A la izquierda, a 9 milímetros de la marca la red manda 104. El maestro **no ha dicho 104 en su vida**: o 86, o 125. Con esa altura la pieza no toca la mesa, y ahí se queda.

A la derecha, la media de unas cuantas alturas parecidas es otra altura parecida. La red copia la rampa casi clavada.

En la mano, cambiar el escalón por la rampa llevó a dos redes de 0 de 50 a 37 y 46 de 50. Las mismas preguntas y la misma red. Solo cambió **cómo contestaba** el maestro.

Quédate con esto si algún día enseñas tú a un robot: no basta con hacerlo bien. Hay que hacerlo **igual** en situaciones que al robot le parecen iguales. En P10.3 lo resolvimos de otra manera: el maestro busca en su propio camino el momento más parecido, y ese camino es suave.""",
    titulo="Una rampa en vez de un escalón"), md('''
## 5. Cuándo preguntar no sirve

Un método que gana siempre no existe. Vamos a buscarle las cosquillas con el mismo coche. Dos casos:

- **El maestro normalito** de C10.2. Le tiembla el pulso, se tuerce y corrige. Ya enseña a volver en sus lecciones.
- **El alumno que no ve su desvío.** El maestro le contesta bien, pero él solo mira la curva.
'''), code('''if listo_2:
    pulso = np.random.default_rng(5)
    normalito = lambda curva, desvio: curva - 0.5 * desvio + pulso.normal(0, 0.05)
    print("CON EL MAESTRO NORMALITO")
    ensena(aprende_mas(normalito, normalito, 0.05)[0])

    curvas = np.concatenate([carretera(600, 1), carretera(600, 2)])                      # el maestro perfecto, y un alumno que no ve el desvío
    respuestas = contesta(curvas, np.concatenate([del_maestro, del_alumno]))
    a = curvas @ respuestas / (curvas @ curvas)                                          # solo puede aprender un número: cuánto caso hacer a la curva
    print()
    print("CON EL PERFECTO, SIN VER EL DESVÍO")
    ensena({"600 preguntas": (a, 0.0)})'''), md('''
**Con el normalito, empate a 50.** Preguntar no estropea nada, pero tampoco hacía falta: sus lecciones ya traían desvíos, y qué hacer con ellos. En la mano nos pasó igual. Con un maestro que ya corregía en sus demostraciones, copiar y preguntar quedaron empatados.

**Con el que no ve su desvío, 5 de 50.** El maestro contestó perfectamente las 600 veces. Pero lo que explica sus respuestas no está entre los números que le llegan al alumno. Es como si alguien te gritara «¡a la derecha!», «¡a la izquierda!» con los ojos tapados: puedes obedecer, pero no aprender cuándo toca cada cosa.

Antes de gastar una tarde de maestro, dos preguntas:

1. ¿Las demostraciones que ya tengo enseñan a **volver**?
2. ¿Puede el robot **notar** aquello en lo que se fija el maestro?

Si la primera es que sí, ahórrate la tarde. Si la segunda es que no, arregla antes los ojos, como en P7.5.

## 6. ¿Y si estudia solo lo nuevo?

Las preguntas son lo mejor que tiene. ¿Para qué repasar lo viejo? Lo probamos en la mano, con el maestro de P10.3. Dos redes de cada clase, 12 piezas cada una:

| Qué estudia la red del final | Apuntes | Tarea entera |
|---|---|---|
| Todo | 1800 | 24 de 24 |
| Unos cuantos, al azar, de todo | 450 | 24 de 24 |
| Solo los de la última ronda | 450 | 19 de 24 |
| Solo los de la última ronda, **y en la anterior también** | 450 | 6 de 24 |

Compara la segunda fila con la tercera. Los mismos apuntes en **cantidad**, y distinta nota. Así que no es que falten apuntes: es de dónde salen. Los de una ronda vienen de cinco o seis viajes, todos de la misma red. Los sacados al azar vienen de más de veinte, del maestro y de dos redes distintas. Lo más probable es que ahí esté la diferencia: más piezas, y más maneras de torcerse.

La última fila enseña que el daño se arrastra: una red que ha estudiado poco variado viaja peor, y sus preguntas también son peores.

De ahí la palabra «juntar» en el nombre del método. Y de la segunda fila sale otra lección, que ahorra dinero: 450 apuntes **bien repartidos** hicieron el trabajo de 1800.

## 7. La factura

Una fábrica no paga apuntes. Paga **horas de una persona**. Y hay dos clases de horas:

- **Con las manos**: enseñando, contestando o llevando el mando.
- **Vigilando**: mirando, por si acaso, mientras la red trabaja sola.

Estos son los tiempos de P10.3:

| | Con las manos | Vigilando | Tarea entera |
|---|---|---|---|
| Recitar | 180 s | 0 s | 0 de 24 |
| Preguntar todo el rato | 180 s | 0 s | 24 de 24 |
| Coger el mando solo si hace falta | 134 s | 145 s | 11 de 12 |

En la tercera fila, los 134 son los 90 de las demostraciones y los 44 que llevó el mando. Los 145 son el resto de esos veinte viajes.

Vigilar no siempre cuesta lo mismo. Si una persona vigila **cuatro robots a la vez**, cada segundo de vigilancia sale a la cuarta parte.
'''), *turno('''
Cada segundo cuesta lo suyo. Suma las dos partes: `manos * precio_manos + vigila * precio_vigila`.
''', '''def factura(manos, vigila, precio_manos, precio_vigila):
    return ...

listo_4 = hecho(factura, 10, 20, 3, 1)
comprueba(respuesta_de(factura, 10, 20, 3, 1) if listo_4 else Ellipsis, 50)
if listo_4:
    print("robots por persona    preguntar    coger el mando")
    for robots in [1, 2, 4, 10]:
        pregunta, corrige = factura(180, 0, 1, 1 / robots), factura(134, 145, 1, 1 / robots)     # cada segundo de manos cuesta 1
        print(f"{robots:>10} {round(pregunta):>20} {round(corrige):>15}   sale mejor {'preguntar' if pregunta < corrige else 'coger el mando'}")''', [
    '''    return manos * precio_manos + vigila * precio_vigila'''],
    "`manos * precio_manos + vigila * precio_vigila`.",
    """Con un robot por persona, sale mejor preguntar todo el rato: ya que está ahí, que trabaje. Con cuatro, se da la vuelta. La persona se pasea, y solo pone las manos donde hace falta.

Ningún método es «el mejor». Depende de **cuántos robots cuida cada persona**, y eso no lo dice ningún artículo: lo dice la fábrica. Ahora ya sabes hacer la cuenta.

Una trampa: la factura no dice nada de la última columna. 11 de 12 no es 24 de 24, y son dos exámenes distintos. Antes de firmar, los dos métodos tienen que pasar **el mismo** examen, con las mismas piezas.""",
    titulo="Lo que cuesta"), md('''
## 8. Lo que esta cuenta no cuenta

- **El maestro contesta sin manos.** El de P10.3 es un programa: ve a la red equivocarse y dice qué haría él, diez veces por segundo. A una persona eso le cuesta muchísimo. Prueba a decir en voz alta cuánto girarías el volante de un coche que conduce otro. Por eso, con personas, se suele usar lo del apartado 7 de P10.3: **coger el mando**, enderezar y devolverlo. Se publicó en 2019 con el nombre de HG-DAgger, y es la base de muchos robots que hoy aprenden con correcciones.
- **Mientras pregunta, la red se equivoca de verdad.** En el simulador, una pieza por los suelos no cuesta nada. Con un brazo real, dejar conducir a una red a medio aprender es peligroso. En la etapa 14 le pondrás límites antes de dejarla sola.
- **El coche corrige en línea recta.** Por eso le basta una ronda. La mano necesitó dos, y en tareas más difíciles hacen falta más.
- **Ninguna pregunta le enseña a ser mejor que el maestro.** Todo lo que aprende sale de él. Para ganarle hace falta otra cosa, que llega en 10.7.

## 9. Para qué te servirá

| Lo de hoy | Dónde vuelve |
|---|---|
| Un fallo que se queda en un fallo | En 10.4 a 10.6: cada método nuevo se mide también empezando fuera de su sitio |
| La media de dos respuestas que se contradicen | En 10.6, donde los dos caminos son buenos y no hay rampa que valga |
| Contar las horas de la persona | En 13.3 y 16.2, cuando haya que decidir qué método compensa, y ponerle precio |
| Coger el mando y devolverlo | En 15.4, con un robot de verdad y contigo al lado |

## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Crecer en línea recta | Al doblar una cosa, la otra se dobla. Es lo contrario de dispararse |
| Respuestas que se contradicen | Dos órdenes distintas para lo que la red ve como la misma situación. Aprende la media |
| Factura | Aquí, lo que cuesta el tiempo de la persona, separando manos y vigilancia |

**Sigue en P10.4.** Hasta hoy la red decide con lo que ve en este instante. ¿Y si lo importante lo vio hace diez segundos?
''')]
