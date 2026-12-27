"""El cuaderno C7.8: Bayes, la duda y lo que vale una pregunta. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun3 import HECHO
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
print("Taller listo.")
'''

C = [md(r'''
# C7.8 · Medir la duda

**Etapa 7, coge y deja. Cuaderno de ciencia.** Acompaña a P7.8 y cierra la etapa.

## Qué vas a entender hoy

En P7.8 la mano cambió de opinión, midió su duda y eligió qué preguntar. Hoy vas a hacer esas tres cosas con lápiz.

1. Por qué una alarma que acierta 95 de cada 100 veces **se equivoca casi siempre** que suena.
2. Cómo se juntan dos pistas, y cuándo no se deben juntar.
3. Cuántas preguntas de sí o no hacen falta para encontrar algo entre un millón.
4. Cuánto **vale** una pregunta antes de hacerla.

Hay cinco «✏ Tu turno». Calcula dos horas; el final del apartado 3 es un buen sitio para parar.
'''), recuerda([
    ("¿Cómo cambiaba la mano de opinión?", "Lo que creía, por lo que se parece, y dividido entre la suma (P7.8)."),
    ("¿Qué es un falso positivo?", "Decir que sí cuando era que no."),
    ("Si dudas entre cuatro cosas iguales, ¿cuántas preguntas de sí o no te faltan?", "Dos (P7.8)."),
]), md('''
## 1. Preparar el taller
'''), code(TALLER + DIECISEIS + MUNDOS + HECHO + CORRECTOR + EXTRA, True), md(r'''
## 2. La alarma que acierta y se equivoca

Una cámara busca piezas rotas. Es buena: de cada 100 rotas, pilla 95. Y de cada 100 sanas, solo se equivoca con 5. **Suena la alarma. ¿Está rota la pieza?**

Casi todo el mundo dice «al 95 por ciento». Vamos a contar. Pasan 1.000 piezas, y en esa fábrica se rompe **1 de cada 100**:

- 10 rotas. La alarma suena en 9 o 10.
- 990 sanas. La alarma suena en el 5 por ciento: 49 o 50.
'''), *turno('''
De todas las veces que suena, ¿qué parte son rotas de verdad? `rotas_que_suenan / (rotas_que_suenan + sanas_que_suenan)`.
''', '''def si_suena_esta_rota(rotas_que_suenan, sanas_que_suenan):
    return ...

comprueba(limpio(respuesta_de(si_suena_esta_rota, 30.0, 10.0)), 0.75)
listo_1 = hecho(si_suena_esta_rota, 30.0, 10.0)
if listo_1:
    print("La misma cámara, en fábricas distintas:")
    for rotas in [500, 100, 10, 1]:
        parte = si_suena_esta_rota(0.95 * rotas, 0.05 * (1000 - rotas))
        print(f"   si se rompen {rotas:>3} de cada 1.000: cuando suena, está rota {round(100 * parte)} de cada 100 veces")''', [
    '''    return rotas_que_suenan / (rotas_que_suenan + sanas_que_suenan)'''],
    "`rotas_que_suenan / (rotas_que_suenan + sanas_que_suenan)`.",
    "Con 1 rota de cada 100, cuando suena casi siempre es **mentira**: 84 de cada 100 veces. La cámara no ha cambiado. Ha cambiado lo que ya era probable antes de que sonara. Hay tantas sanas que hasta un error pequeño en ellas hace mucho ruido. Es la primera pregunta que debes hacer a quien te venda una inspección: ¿y cuántas se rompen aquí?",
    titulo="Contar piezas"), md(r'''
## 3. Juntar pistas

Suena la alarma, y no paras la fábrica. Mandas la pieza a una **segunda** cámara. ¿Cuánto cambia la cosa? Hay una manera cómoda de hacer la cuenta: con **apuestas**. En vez de «1 de cada 100», di «1 contra 99».

Cada pista multiplica la apuesta por un número: cuántas veces más suena con una rota que con una sana. Nuestra cámara, 95 contra 5: **19 veces**.

$$\text{apuesta nueva} = \text{apuesta} \times \text{veces}$$
'''), *turno('''
Escribe la apuesta después de varias pistas iguales: `apuesta * veces**pistas`.
''', '''def tras_las_pistas(apuesta, veces, pistas):
    return ...

comprueba(limpio(respuesta_de(tras_las_pistas, 0.5, 2.0, 3)), 4.0)
listo_2 = listo_1 and hecho(tras_las_pistas, 0.5, 2.0, 3)
if listo_2:
    for pistas in range(4):
        apuesta = tras_las_pistas(1 / 99, 19, pistas)
        print(f"alarmas que suenan, {pistas}: {con_coma(apuesta, 2):>6} contra 1. Está rota {con_coma(100 * apuesta / (1 + apuesta))} de cada 100 veces")''', [
    '''    return apuesta * veces**pistas'''],
    "`apuesta * veces**pistas`.",
    "Con una, 16 de cada 100. Con dos, 78. Con tres, 98 y pico. Dos aparatos regulares, juntos, valen más que uno buenísimo. Es lo que hacía la mano al palpar dos veces.",
    titulo="Apostar"), md('''
**Cuidado con esto.** Vale si cada pista va **por su cuenta**. Si las dos cámaras son iguales y están en el mismo sitio, el mismo reflejo las engaña a las dos. La segunda no te dice nada nuevo. Es como leer la misma noticia en dos periódicos que la han copiado del mismo sitio. Para que sumen, tienen que mirar de manera **distinta**: una con luz y otra con tacto, por ejemplo.

**Buen sitio para parar.**
'''), md(r'''
## 4. Partir por la mitad

Pienso un número del 1 al 8, y tú preguntas. «¿Es mayor que 4?» «¿Mayor que 6?» «¿Es el 7?» Con tres preguntas lo tienes, siempre. Cada una parte por la mitad lo que queda: 8, 4, 2, 1.

¿Y entre un millón? El **logaritmo en base 2** es eso: cuántas veces hay que partir por la mitad hasta quedarse en uno.
'''), *turno('''
En NumPy: `np.log2(cuantas)`.
''', '''def preguntas_que_faltan(cuantas):
    return ...

comprueba(limpio(respuesta_de(preguntas_que_faltan, 8)), 3.0)
listo_3 = listo_2 and hecho(preguntas_que_faltan, 8)
if listo_3:
    for nombre, cuantas in [("las piezas de P7.8", 8), ("una carta de la baraja", 40), ("una palabra del diccionario", 93000), ("una persona de España", 49e6), ("una persona del mundo", 8.2e9)]:
        print(f"{nombre:<30} {con_coma(preguntas_que_faltan(cuantas)):>5} preguntas")''', [
    '''    return np.log2(cuantas)'''],
    "`np.log2(cuantas)`.",
    "Con 33 preguntas bien hechas encuentras a **cualquier** persona del planeta. El truco está en «bien hechas». «¿Es mujer?» parte por la mitad. «¿Se llama Ulises?» casi seguro que no, y te quedas como estabas.",
    titulo="El juego de las preguntas"), md(r'''
## 5. La duda de una moneda

¿Y si las cosas no son igual de probables? Una pieza está rota con probabilidad `p`, y sana con `1 - p`. La duda es:

$$\text{duda} = -p \log_2 p - (1-p) \log_2 (1-p)$$

Es una media: cada posibilidad cuesta sus preguntas, y pesa lo probable que es.
'''), *turno('''
Escríbela: `-p * np.log2(p) - (1 - p) * np.log2(1 - p)`.
''', '''def duda_de_dos(p):
    return ...

comprueba(limpio(respuesta_de(duda_de_dos, 0.5)), 1.0)
listo_4 = listo_3 and hecho(duda_de_dos, 0.5)
if listo_4:
    p = np.linspace(0.001, 0.999, 300)
    plt.figure(figsize=(7, 3))
    plt.plot(p, duda_de_dos(p), color=AZUL)
    for punto, nombre in [(0.01, "1 de cada 100"), (0.16, "tras la alarma"), (0.5, "cara o cruz")]:
        plt.plot(punto, duda_de_dos(punto), "o", color=ROJO)
        plt.annotate(f"{nombre}: {con_coma(duda_de_dos(punto), 2)}", (punto, duda_de_dos(punto)), xytext=(8, -12), textcoords="offset points", fontsize=8)
    plt.xlabel("probabilidad de que esté rota")
    plt.ylabel("duda (preguntas)")
    plt.show()''', [
    '''    return -p * np.log2(p) - (1 - p) * np.log2(1 - p)'''],
    "`-p * np.log2(p) - (1 - p) * np.log2(1 - p)`.",
    "La duda más grande está en el medio, y en las puntas no hay ninguna. Ahora mira los dos puntos de la izquierda, porque tienen miga. Antes de la alarma casi no dudabas: seguro que está sana. Suena, y dudas **mucho más**. ¿Una pista que te hace dudar? Sí, y es buena señal: estabas demasiado tranquilo. De media, las pistas quitan duda. Una suelta puede ponerla.",
    titulo="La joroba"), md(r'''
## 6. Lo que vale una pregunta

Antes de preguntar no sabes qué te van a contestar. Pero sí puedes calcular cuánta duda te quedará **de media**. Lo que vale la pregunta es la diferencia:

$$\text{vale} = \text{duda antes} - \text{duda media después}$$

Con ocho piezas iguales, una pregunta las separa en un grupo de `n` y otro de `8 - n`. Después, te toca buscar dentro de uno de los dos.
'''), *turno('''
Te damos la probabilidad de caer en cada grupo, `p`, y la duda que quedaría en cada uno, `quedan`. Escribe lo que vale: `antes - np.sum(p * quedan)`.
''', '''def lo_que_vale(antes, p, quedan):
    return ...

prueba = 3.0, np.array([0.5, 0.5]), np.array([2.0, 1.0])
comprueba(limpio(respuesta_de(lo_que_vale, *prueba)), 1.5)
listo = listo_4 and hecho(lo_que_vale, *prueba)
if listo:
    valen = []
    for n in range(1, 8):
        grupos = np.array([n, 8 - n])
        valen.append(lo_que_vale(3.0, grupos / 8, np.log2(grupos)))
    plt.figure(figsize=(7, 2.8))
    plt.bar(range(1, 8), valen, color=[VERDE if v == max(valen) else GRIS for v in valen])
    plt.xticks(range(1, 8), [f"{n} y {8 - n}" for n in range(1, 8)])
    plt.xlabel("cómo parte las ocho piezas")
    plt.ylabel("preguntas que vale")
    plt.show()
    print("¿Y si cada palpada tarda distinto? Lo que cuenta es lo que vale por segundo:")
    for nombre, vale, segundos in [("rozar con un dedo", 1.0, 1.2), ("levantar", 1.0, 2.0), ("cerrar la mano entera", 1.6, 3.5)]:
        print(f"   {nombre:<24} vale {con_coma(vale)}, y tarda {con_coma(segundos)} s: {con_coma(vale / segundos, 2)} por segundo")''', [
    '''    return antes - np.sum(p * quedan)'''],
    "`antes - np.sum(p * quedan)`.",
    "Partir por la mitad vale una pregunta entera, que es lo máximo que puede dar un sí o un no. Partir en 1 y 7, la mitad de eso. Y fíjate en la última tabla. Cerrar la mano entera dice más que rozar, y aun así compensa rozar **dos veces**. En una fábrica no se cuentan preguntas. Se cuentan segundos.",
    titulo="Antes de preguntar"), md('''
> **Para recordar:** una medida vale lo que te hace cambiar de opinión. Si ya sabes lo que va a salir, no la hagas.

## 7. Y la cámara, ¿qué pinta aquí?

Mirar es la pregunta más barata que existe: una foto tarda milésimas y contesta a mil cosas a la vez. Por eso la mano mira primero. Pero hay preguntas que no contesta por muchas fotos que haga: cuánto pesa, si está suelto por dentro, si resbala. Hacer otra foto cuando la duda es el peso vale **cero**. Saber eso es saber cuándo hay que dejar de mirar y tocar.

## 8. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Olvidar lo probable que era antes | Crees a la alarma, y casi siempre es mentira | Cuenta piezas: 1.000, y a repartir |
| Contar dos veces la misma pista | Muy segura, y equivocada | Que las pistas sean de verdad distintas |
| Poner una probabilidad a cero | Nada la podrá levantar nunca: cero por lo que sea es cero | Deja siempre un poquito |
| Seguir midiendo cuando ya da igual | Tiempo tirado | Para cuando la decisión ya no vaya a cambiar |

## 9. Qué está simplificado

- **La mano solo mira un paso por delante.** Elige la mejor palpada de ahora, no la mejor pareja de palpadas. Casi siempre sale bien. Buscar el mejor plan entero cuesta muchísimo más.
- **Equivocarse cuesta siempre lo mismo.** En una fábrica, no. Dejar pasar un freno roto es peor que tirar uno bueno, y entonces no basta con mirar la duda. Lo viste con los euros de P6.4.
- **Solo hay ocho cosas posibles.** Con infinitas posibilidades, como un sitio en milímetros, la idea es la misma, y las sumas se hacen con campanas, como en C4.2.
'''), md('''
## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Probabilidad previa | Lo que creías antes de la pista |
| Apuesta (*odds*) | Cuántas veces es más probable que sí que que no |
| Bit | La duda de una moneda. Una pregunta de sí o no |
| Ganancia de información | La duda que te quita una medida, de media |

**Has terminado la etapa 7.** La mano llega sin tropezar, coge, deja, lleva un vaso de agua sin derramarlo, se calibra el ojo, encuentra piezas, aprende de otra y pregunta cuando duda. En la etapa 8 le ponemos un **brazo**.
''')]
