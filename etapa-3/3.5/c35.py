"""El cuaderno C3.5: sobreajuste, parar a tiempo y cuántos datos hacen falta. Lo monta generar_cuadernos.py."""
from comun import MUNDOS
from comun2 import AJUSTE, ALBUM, CUERPO, OJO
from comun3 import ANTORCHA, HECHO, RECTAS
from cuaderno import CORRECTOR, DIECISEIS, TALLER, code, md, recuerda, turno

EXTRA = '''
# --- N. Lo que usa este cuaderno ---
montar_ojo()
ordenes, sitios = balbucear_midiendo(1000, np.random.default_rng(35))
indice, yema = ordenes[:, :4], sitios[:, 0]
indice_nuevo, yema_nueva = indice[640:], yema[640:]            # los 360 últimos no se tocan: son el examen

def error_en_mm(prediccion, verdad):
    return np.sqrt(((prediccion - verdad) ** 2).sum(axis=1)).mean()

def entrenar(x, y, capas=(64,), epocas=150, freno=0.0, semilla=0, cada=5, lote=32):
    """La de P3.5, con dos añadidos: varias capas y un freno para los pesos. Devuelve la curva (época, error en los suyos,
    error en el examen) y cómo predecir."""
    torch.manual_seed(semilla)
    media_x, desv_x, media_y, desv_y = x.mean(axis=0), x.std(axis=0), y.mean(axis=0), y.std(axis=0)
    tensor = lambda tabla: torch.tensor(tabla, dtype=torch.float32)
    zx, zy = tensor((x - media_x) / desv_x), tensor((y - media_y) / desv_y)
    vagones, entran = [], x.shape[1]
    for neuronas in capas:
        vagones += [torch.nn.Linear(entran, neuronas), torch.nn.ReLU()]
        entran = neuronas
    red = torch.nn.Sequential(*vagones, torch.nn.Linear(entran, y.shape[1]))
    optimizador = torch.optim.AdamW(red.parameters(), lr=0.003, weight_decay=freno)

    def predecir(nuevas):
        with torch.no_grad():
            return red(tensor((np.atleast_2d(nuevas) - media_x) / desv_x)).numpy() * desv_y + media_y

    curva = []
    for epoca in range(1, epocas + 1):
        for grupo in torch.randperm(len(zx)).split(lote):
            optimizador.zero_grad()
            ((red(zx[grupo]) - zy[grupo]) ** 2).mean().backward()
            optimizador.step()
        if epoca % cada == 0:
            curva.append([epoca, error_en_mm(predecir(x), y), error_en_mm(predecir(indice_nuevo), yema_nueva)])
    return np.array(curva), predecir

print("Taller listo.")
'''

C = [md(r'''
# C3.5 · Memorizar no es aprender

**Etapa 3, se reconoce. Cuaderno de ciencia.** Acompaña a P3.5.

## Qué vas a entender hoy

En P3.5 la red salió casi perfecta. Demasiado fácil: en el simulador, las medidas no tienen **ni un error**. Hoy se las estropeamos, como en la vida real, y verás a la red hacer algo inquietante: aprenderse **los errores** con todo detalle.

1. Por qué entrenar **más** puede dar un robot **peor**.
2. Tres remedios: parar a tiempo, frenar los pesos y conseguir más datos.
3. Cómo se hace trampa **sin querer**, y por qué hacen falta tres montones de datos y no dos.
4. Cómo es posible que una red acierte más que **el maestro que la enseñó**.

Hay cinco «✏ Tu turno». Calcula hora y tres cuartos; el final del apartado 4 es buen sitio para parar.
'''), recuerda([
    ("¿Cómo se reconoce el sobreajuste?", "Las dos curvas se separan: en los datos propios el error baja, y en los nuevos no."),
    ("¿Qué es una época?", "Una vuelta completa a todos los datos de entrenar."),
    ("¿Cuánto baja el error de una media si mides cuatro veces más?", "A la mitad: baja con la raíz de cuántas medidas hay."),
]), md('''
## 1. Preparar el taller

El de siempre. La mano hace 1.000 balbuceos nada más empezar: tarda unos segundos.
'''), code(TALLER + DIECISEIS + MUNDOS + CUERPO + AJUSTE + OJO + ALBUM + HECHO + RECTAS + ANTORCHA + CORRECTOR + EXTRA, True), md('''
## 2. Contar pasos

Primero, vocabulario, porque estos tres números salen en todos los artículos: **datos**, **lote** y **épocas**. En una época, los datos se reparten en lotes, y en cada lote se da un paso.
'''), *turno('''
¿Cuántos pasos se dan en total? Los lotes de una época son `datos / lote`, redondeado **hacia arriba** (`np.ceil`), porque el último puede ir medio vacío.
''', '''def pasos_totales(datos_que_hay, lote, epocas):
    return ...

comprueba(limpio(pasos_totales(500, 32, 150)), 2400.0)
if hecho(pasos_totales, 500, 32, 150):
    print("La red de P3.5:", int(pasos_totales(500, 32, 150)), "pasos")
    print("Un millón de fotos, lotes de 256 y 90 vueltas:", f"{int(pasos_totales(1000000, 256, 90)):,}".replace(",", "."), "pasos")''', [
    '''    return np.ceil(datos_que_hay / lote) * epocas'''],
    "`np.ceil(datos_que_hay / lote) * epocas`.",
    "La segunda cuenta es la de las primeras redes que reconocieron objetos en fotos. A cien pasos por segundo, una hora. A uno, cuatro días. De ahí las tarjetas gráficas.",
    titulo="Datos, lotes y épocas"), md('''
## 3. Un maestro que se equivoca

Ahora, la vida real. El aparato que mide dónde está la yema **tiembla**: cada medida se va unos 6 milímetros en cada dirección, al azar. Y solo tenemos **100** balbuceos. Entrenamos una red grande durante mucho rato:
'''), code('''azar = np.random.default_rng(0)
yema_ruidosa = yema + azar.normal(0, 6, yema.shape)              # lo que mide un aparato que tiembla
curva, _ = entrenar(indice[:100], yema_ruidosa[:100], (128, 128), 400, lote=16, cada=2)
plt.figure(figsize=(7.5, 3.8))
plt.plot(curva[:, 0], curva[:, 1], color=AZUL, linewidth=2, label="en los 100 que ha usado")
plt.plot(curva[:, 0], curva[:, 2], color=ROJO, linewidth=2, label="en posturas nuevas")
plt.ylim(0, 16)
plt.xlabel("épocas")
plt.ylabel("error (mm)")
plt.legend()
plt.show()
print("Al final: en los suyos,", con_coma(curva[-1, 1]), "mm | en los nuevos,", con_coma(curva[-1, 2]), "mm")'''), md('''
**Mira la roja.** Baja muy deprisa… y luego **sube**. Cuanto más estudia, peor sabe hacerlo.

Al principio aprende lo que todas las medidas tienen en común: la forma del dedo. Cuando ya no queda más de eso, para seguir bajando el castigo solo puede hacer una cosa: aprenderse **el temblor** de cada medida. Y el temblor no se repite.

Es un estudiante que se ha aprendido hasta las erratas del libro.
'''), md('''
## 4. Tres remedios

### 4.1. Parar a tiempo

El más barato. Mira la curva de los nuevos y quédate con la red del momento en que estaba más abajo.
'''), *turno('''
`curva` tiene tres columnas: época, error en los suyos y error en los nuevos. Devuelve **la época** en la que el error en los nuevos era menor.

`curva[:, 2].argmin()` da la fila; la época está en la columna 0 de esa fila.
''', '''def mejor_epoca(curva):
    return ...

comprueba(limpio(mejor_epoca(np.array([[5, 9, 8], [10, 5, 6], [15, 2, 7.0]]))), 10.0)
if hecho(mejor_epoca, curva):
    cuando = int(mejor_epoca(curva))
    fila = curva[curva[:, 0] == cuando][0]
    print("Había que parar en la época", cuando, "| ahí fallaba", con_coma(fila[2]), "mm en los nuevos, y al final,", con_coma(curva[-1, 2]))''', [
    '''    return curva[curva[:, 2].argmin(), 0]'''],
    "`curva[curva[:, 2].argmin(), 0]`.",
    "Casi la mitad de error, y en mucho menos tiempo. Se llama *early stopping*. Fíjate en que en ese momento, en **los suyos**, fallaba bastante más que al final. Mirando solo la azul, nadie habría parado.",
    titulo="Parar a tiempo"), md(r'''
### 4.2. Un freno para los pesos

Para aprenderse un temblor hace falta doblarse mucho y muy deprisa, y eso pide pesos **grandes**. Así que se les pone precio: al castigo se le añade un poco por cada peso, al cuadrado.

$$\text{castigo total} = \text{fallo medio al cuadrado} + \text{freno} \cdot \text{suma de los pesos al cuadrado}$$

La red solo hará grande un peso si de verdad **le compensa**. Se llama *weight decay*, y es un muelle que tira de cada mando hacia cero.
'''), *turno('''
Escribe el castigo total.

La celda entrena la misma red con cuatro frenos.
''', '''def castigo_total(fallos, pesos, freno):
    return ...

comprueba(limpio(castigo_total(np.array([1.0, 3.0]), np.array([2.0, -1.0]), 0.1)), 5.5)
if hecho(castigo_total, np.array([1.0]), np.array([1.0]), 0.1):
    figura, cuadro = plt.subplots(figsize=(7.5, 3.6))
    for freno, color in [(0, ROJO), (0.3, "#c08a00"), (1, VERDE), (8, GRIS)]:
        con_freno, _ = entrenar(indice[:100], yema_ruidosa[:100], (128, 128), 400, freno=freno, lote=16, cada=10)
        cuadro.plot(con_freno[:, 0], con_freno[:, 2], color=color, linewidth=2, label=f"freno {con_coma(freno, 1)}")
        print(f"freno {con_coma(freno, 1):>4}: acaba fallando {con_coma(con_freno[-1, 2])} mm en los nuevos")
    cuadro.set_ylim(0, 16)
    cuadro.set_xlabel("épocas")
    cuadro.set_ylabel("error en posturas nuevas (mm)")
    cuadro.legend()
    plt.show()''', [
    '''    return (fallos ** 2).mean() + freno * (pesos ** 2).sum()'''],
    "`(fallos ** 2).mean() + freno * (pesos ** 2).sum()`.",
    "Con un freno adecuado, la curva ya no sube: puedes dejarla entrenando sin miedo. Con uno exagerado, la red no se atreve a doblarse, y tampoco aprende. (PyTorch lo aplica de una manera un poco distinta, encogiendo los pesos en cada paso; la idea es la misma.)",
    titulo="Pagar por los pesos"), md('''
### 4.3. Más datos

El mejor remedio, y el más caro. Con más balbuceos, el temblor de uno tapa el de otro. (Con las medidas ruidosas, además, paramos a tiempo.)
'''), code('''cuantos = [40, 80, 160, 320, 640]
limpios, ruidosos = [], []
for n in cuantos:
    vueltas = 100000 // n                                        # con menos datos, más vueltas: así dan pasos parecidos
    limpios.append(entrenar(indice[:n], yema[:n], (64,), vueltas, cada=vueltas)[0][-1, 2])
    ruidosos.append(entrenar(indice[:n], yema_ruidosa[:n], (64,), vueltas // 2, cada=max(1, vueltas // 60))[0][:, 2].min())   # parando a tiempo
plt.figure(figsize=(7, 3.6))
plt.plot(cuantos, limpios, "o-", color=AZUL, label="medidas perfectas")
plt.plot(cuantos, ruidosos, "o-", color=ROJO, label="medidas con 6 mm de temblor")
plt.xscale("log")
plt.yscale("log")
plt.xticks(cuantos, cuantos)
plt.yticks([0.5, 1, 2, 5, 10], ["0,5", "1", "2", "5", "10"])
plt.minorticks_off()
plt.xlabel("balbuceos")
plt.ylabel("error (mm)")
plt.legend()
plt.show()'''), *turno('''
Esa gráfica, dibujada así (cada raya, el doble que la anterior), sale casi recta. Quiere decir que **cada vez que doblas los datos, el error se multiplica más o menos por lo mismo**. Calcula ese número: la media de dividir cada error entre el anterior.

`errores[1:]` son todos menos el primero; `errores[:-1]`, todos menos el último.
''', '''def factor_al_doblar(errores):
    errores = np.array(errores)
    return ...

comprueba(limpio(factor_al_doblar([8, 4, 2, 1])), 0.5)
if hecho(factor_al_doblar, [8, 4, 2, 1]):
    print("Con medidas perfectas, doblar los datos multiplica el error por", con_coma(factor_al_doblar(limpios), 2))
    print("Con medidas ruidosas, por", con_coma(factor_al_doblar(ruidosos), 2))
    f = factor_al_doblar(ruidosos)
    if f < 1: print("Para bajar el error ruidoso a la mitad harían falta unas", con_coma(2 ** (np.log(0.5) / np.log(f)), 0), "veces más balbuceos")''', [
    '''    return (errores[1:] / errores[:-1]).mean()'''],
    "`(errores[1:] / errores[:-1]).mean()`.",
    "Con esto se hacen **presupuestos**. Antes de pasar tres semanas recogiendo datos, prueba con pocos, dibuja esta recta y mira dónde te llevará. Las empresas que entrenan redes gigantes deciden así cuánto gastar.",
    titulo="El precio de la mitad"), md('''
**Buen sitio para parar.**

> **Para recordar:** contra el sobreajuste, parar a tiempo es gratis, frenar los pesos es barato, y más datos es lo mejor.
'''), md('''
## 5. Hacer trampa sin querer

En el apartado 4.1 elegimos la mejor época **mirando los datos nuevos**. ¿Y qué nota le ponemos ahora a la red? Si usamos esos mismos datos… los hemos usado para elegir. Ya no son nuevos.

¿Es para tanto? Vamos a exagerarlo. Cien «modelos» que son **pura chiripa**: contestan al azar a preguntas de sí o no. Los examinamos con 20 preguntas y nos quedamos con el mejor.
'''), code('''azar = np.random.default_rng(2)
verdad = azar.random(20) < 0.5
aciertos = np.array([((azar.random(20) < 0.5) == verdad).mean() for _ in range(100)])
ganador = aciertos.argmax()
print("El mejor de los cien acierta el", con_coma(100 * aciertos[ganador], 0), "%. ¡Contratado!")
otra_verdad = azar.random(1000) < 0.5
print("Con mil preguntas nuevas, el ganador acierta el", con_coma(100 * ((azar.random(1000) < 0.5) == otra_verdad).mean(), 0), "%")'''), md('''
Es el error del que busca mucho, de C3.1. Elegir es **mirar**, y un examen que se mira se gasta.

Por eso los profesionales hacen **tres** montones:

| Montón | Para qué | Cuántas veces se mira |
|---|---|---|
| **Entrenar** | Girar los mandos | Todas |
| **Validar** | Elegir: cuándo parar, qué freno, cuántas neuronas | Muchas |
| **Examen** | Poner la nota final | **Una** |
'''), *turno('''
Parte una tabla en los tres montones: el 70 % primero, el 15 % siguiente y el 15 % último. `a` y `b` son las posiciones de los dos cortes.
''', '''def tres_montones(tabla):
    a = round(len(tabla) * 0.70)
    b = round(len(tabla) * 0.85)
    return ..., ..., ...

trozos = tres_montones(np.arange(20))
comprueba([len(t) if t is not ... else t for t in trozos] + ([int(trozos[1][0])] if trozos[1] is not ... else []), [14, 3, 3, 14])''', [
    '''    return tabla[:a], tabla[a:b], tabla[b:]'''],
    "`tabla[:a]`, `tabla[a:b]` y `tabla[b:]`.",
    "Si los datos vienen en orden (por fecha, por robot, por persona), **baraja antes de cortar**, o piensa bien el corte: si quieres que el robot funcione en una fábrica nueva, en el examen tiene que haber una fábrica que no esté en los otros dos.",
    titulo="Tres montones"), md('''
## 6. Lo que ve la mano: el alumno que supera al maestro

Una sorpresa para terminar. Las medidas tenían un temblor de 6 milímetros en cada dirección. ¿Cuánto falla el **aparato** que hizo de maestro, y cuánto la red que aprendió de él?
'''), code('''curva, predecir = entrenar(indice[:640], yema_ruidosa[:640], (64,), 100, freno=0.3)
print("El maestro, el aparato de medir, falla de media", con_coma(error_en_mm(yema_ruidosa[640:], yema[640:])), "mm")
print("La red que ha aprendido de él falla de media  ", con_coma(error_en_mm(predecir(indice_nuevo), yema_nueva)), "mm")'''), md('''
**Varias veces menos.** No ha visto en su vida una sola medida correcta, y sabe la respuesta mejor que quien se la enseñó.

No es magia. Es la media de C2.5. Cada medida es *la verdad más un temblor*. El temblor va cada vez hacia un lado y no se puede predecir, así que la red, si no la dejas memorizar, se queda con lo único que se repite: **la verdad**.

Por eso la mano podrá aprender de su propio ojo, que se equivoca por unos píxeles, y acabar sabiendo dónde están sus dedos **mejor de lo que los ve**. Lo harás en 3.8.

⚠️ **Con una condición**: que los errores vayan cada uno por su lado. Si el aparato estuviera mal puesto y midiera siempre 6 mm de más, la red aprendería esos 6 mm con todo cariño.
'''), md('''
## 7. Errores típicos

| Error | Qué pasa | Cómo es |
|---|---|---|
| Presumir del error de entrenar | Puede ser cero y no saber nada | El del examen |
| Entrenar «un poco más, por si acaso» | La roja sube | Parar, o poner un freno |
| Elegir con el examen | La nota sale mejor de lo que es | Tres montones |
| Repetir casi los mismos datos en los dos montones | Dos fotos seguidas de un vídeo son la misma pregunta | Cortar por sesiones, no por fotos |
| Red pequeña «para que no memorice» | A veces no le llega para aprender | Mejor grande y con freno |

## 8. Qué está simplificado

- **Las redes gigantes** tienen muchos más mandos que datos y a veces no se sobreajustan como dirían estas curvas. Por qué ocurre es un tema de investigación abierto.
- **El factor al doblar** no es constante para siempre: si las medidas tienen un límite, la curva se aplana.
- **El freno y la parada** se eligen probando. No hay una fórmula que diga cuál es el bueno antes de empezar.
'''), md('''
## 9. Por dentro: el código

**Este apartado es de consulta: puedes saltártelo.** Los bloques anteriores son los de P3.5. Lo nuevo está en N.

| Orden | Qué hace |
|---|---|
| `entrenar(x, y, capas, epocas, freno, ...)` | La de P3.5, y admite varias capas: `(128, 128)` son dos de 128 |
| `torch.optim.AdamW(..., weight_decay=freno)` | Adam, con el freno para los pesos |
| `torch.nn.Sequential(*vagones, ...)` | El asterisco saca los vagones de la lista |

| En las celdas | Qué es |
|---|---|
| `plt.xscale("log")` | Un eje en el que cada raya multiplica en vez de sumar |
| `100000 // n` | Con menos datos, más vueltas, para dar un número parecido de pasos |
'''), md('''
## 10. Palabras nuevas

| Palabra | Qué es |
|---|---|
| Parar a tiempo (*early stopping*) | Quedarse con la red de cuando mejor lo hacía en datos no vistos |
| Freno de los pesos (*weight decay*) | Cobrar por cada peso grande |
| Regularización | Cualquier truco para que no memorice |
| Validación | El montón que se usa para elegir |
| Ruido en las etiquetas | Que las respuestas con las que se aprende tengan errores |

**Sigue en P3.6.** La red sabe dónde está su yema, y no puede explicar por qué. Hay otra manera de saberlo, que tiene siglos y no necesita ni un balbuceo: **la geometría**. Vas a enfrentarlas.
''')]
