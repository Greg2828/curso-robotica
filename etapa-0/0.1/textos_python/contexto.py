"""Recuadros «Para qué te servirá» de Py0.1: uno por apartado, justo debajo de su título.
Cada uno es (la idea de fondo, [dónde vuelve a salir en el curso]). Si cambia el índice maestro,
revisa que los números de tema sigan siendo ciertos."""

CONTEXTO = {
    "celda": ("Los cuadernos son tu laboratorio: escribes un poco, lo ejecutas, miras el resultado y cambias algo. Así trabajan también los investigadores de robótica cuando prueban una idea. La memoria del cuaderno es a la vez una ventaja y una trampa. Guarda lo que has hecho, pero si ejecutas las celdas desordenadas puede guardar cosas que ya no corresponden a lo que ves escrito.", [
        "**Todo el curso, hasta la etapa 13**: cada tema son cuadernos como este, en la Raspberry o en Colab.",
        "**Tema 0.4**: guardar el trabajo en archivos, también las fotos. Lo que solo está en la memoria del cuaderno se pierde al reiniciar.",
        "**Tema 2.5**: generar 2.000 posturas con su foto lleva un buen rato. Ahí verás por qué conviene guardarlas en disco en vez de repetir el cálculo cada vez.",
        "**Tema 14.1**: dejarás Colab por un ordenador propio con Linux y su terminal, y verás que el cuaderno es solo una de las maneras de ejecutar Python."]),
    "print": ("`print` es la ventana por la que miras dentro del programa. El robot no te habla: si quieres saber qué vale un ángulo, qué ha visto la cámara o si una red está aprendiendo, se lo preguntas con un `print`. Es la herramienta más humilde y la que más usarás para encontrar fallos. Los comentarios son lo contrario: no los lee el ordenador, sino la persona que vendrá después, que muchas veces serás tú dentro de un mes.", [
        "**Tema 0.4**: para encontrar el fallo de un programa roto, lo primero es poner `print` en varios sitios y ver dónde deja de valer lo que esperabas.",
        "**Tema 3.5**: mientras una red aprende, escribirás su error cada pocas vueltas para ver si baja.",
        "**Tema 5.8**: un informe que otra persona pueda repetir necesita código con comentarios que expliquen qué hace cada parte y por qué."]),
    "numeros": ("Un robot es, por dentro, una máquina de hacer cuentas. Cada 2 milésimas de segundo el simulador calcula dónde estará cada pieza. Un controlador decide la fuerza de cada motor con una resta y unas multiplicaciones. Una red neuronal son millones de multiplicaciones y sumas. Todas son las cuentas de esta tabla, repetidas muchísimas veces. Y la rareza de `0.1 + 0.2` explica algo que verás en todos los hitos: dos decimales nunca se comparan esperando que sean exactamente iguales, sino con un margen.", [
        "**Tema 2.2**: el control PD, la forma más común de mover un motor, es una línea de cuentas: fuerza = rigidez × (meta − ángulo) − freno × velocidad.",
        "**Tema 0.4 (ciencia)**: potencias y raíces con `**`. Con ellas se calcula la distancia entre dos puntos de la foto, y en el tema 3.2 el error de un modelo, que se eleva al cuadrado.",
        "**Los hitos de todo el curso**: «coincide con un 1 % de margen», «error menor de 5 mm». `abs()` mide lo lejos que te quedas, sin importar hacia qué lado.",
        "**`%`**: «saca una foto cada 4 pasos» es preguntar si `paso % 4 == 0`, es decir, si el resto de dividir entre 4 es cero. Lo usarás al grabar vídeos y datos."]),
    "variables": ("Las variables guardan el **estado**: cómo está todo en este momento. Y la línea rara `fallos = fallos + 1` es, sin exagerar, la idea más importante del curso. «Lo nuevo = lo de antes + un cambio» es cómo avanza el simulador en cada paso, cómo se va sumando la nota de un intento y cómo aprende una red neuronal: corrigiendo sus números un poquito, millones de veces.", [
        "**C0.2 y tema 1.2**: ángulo nuevo = ángulo antes + velocidad × 0,002. Así funciona un simulador por dentro, y en el 1.2 escribirás el tuyo.",
        "**Tema 3.3**: el descenso de gradiente, número nuevo = número antes − paso × corrección, es aprender escrito en una línea. Tienes un adelanto en el apartado §aprender.",
        "**Etapa 5**: la nota de un intento se acumula paso a paso: `nota = nota + recompensa`.",
        "**Todos los hitos**: contar aciertos y fallos, como el «lo pulsa 95 de cada 100 veces» del tema 5.1."]),
    "textos": ("Los textos parecen lo menos robótico de Python, pero son el pegamento. MuJoCo llama por su nombre a cada pieza, motor y sensor. Los archivos se llaman con textos. Y los resultados que enseñas a otras personas son textos bien escritos. Las *f-strings* te ahorrarán mucho trabajo.", [
        "**Tema 2.1**: recorrerás las 16 articulaciones de la mano por su nombre, formando nombres como `if_mcp_act` con textos pegados.",
        "**Tema 2.5**: guardarás 2.000 fotos, cada una con su nombre, como `f\"balbuceo_{n:04d}.png\"`. El formato `04d` rellena con ceros delante, y la foto 7 se llama `balbuceo_0007.png`.",
        "**Temas 5.8 y 13.1**: informes y hojas de requisitos con números redondeados y bien alineados.",
        "**Tema 10.8 (opcional)**: la orden al robot será una frase, como «coge el cilindro rojo», y un modelo de lenguaje la convertirá en movimiento."]),
    "tipos": ("El tipo dice qué clase de dato es, y eso decide qué puedes hacer con él. En robótica importa más de lo que parece. Contar (`int`) y medir (`float`) no son lo mismo. Y `None` es la manera honrada de decir «no lo sé». Un robot que confunde «no veo la yema» con «la yema está en la esquina 0, 0» se equivoca con total seguridad, y eso es peligroso.", [
        "**Tema 0.2**: verás que reconocer la postura comparando fotos tiene un defecto: siempre elige alguna, aunque ninguna se parezca. Contestar «no lo sé» cuando nada se parece lo bastante es la solución honrada.",
        "**Tema 3.5**: PyTorch, la biblioteca de redes neuronales, también tiene tipos. Una foto llega como enteros de 0 a 255 y hay que convertirla a decimales antes de dársela a la red.",
        "**Tema 3.11**: una de las averías de entrenamiento que aprenderás a reconocer es la escala de los datos: números de 0 a 255 donde la red esperaba números pequeños."]),
    "listas": ("Una lista es una cosa **detrás de otra**, y eso es el tiempo. Un vídeo es una lista de fotos. Un movimiento es una lista de posturas. La experiencia de un robot es una lista larguísima de «vi esto, hice esto, pasó esto». Casi todo lo que la mano aprende, lo aprende de listas así. Las rebanadas sirven para quedarse con un trozo: las últimas fotos, o la primera mitad de los datos.", [
        "**Tema 0.3**: una coreografía de dedos es una lista de posturas que la mano recorre.",
        "**Tema 2.5**: el balbuceo motor guarda 2.000 posturas al azar, cada una con su foto. Son los primeros datos con los que la mano aprenderá sobre sí misma.",
        "**Tema 3.5**: los datos se parten en dos trozos con rebanadas, como `datos[:400]` y `datos[400:]`: uno para aprender y otro para comprobar con casos que la red no ha visto.",
        "**Temas 5.7, 6.4 y 10.1**: la memoria de experiencia y las demostraciones son listas de intentos, y la red con memoria mira las últimas posturas, `historia[-10:]`."]),
    "repartir": ("Muchas órdenes devuelven varias cosas a la vez, y desempaquetar es la forma limpia de recogerlas, cada una en su caja y con un nombre que diga qué es. `c, f = punto` se lee mucho mejor que andar con `punto[0]` y `punto[1]`.", [
        "**Tema 2.4**: un punto del espacio tiene tres números y su píxel en la foto dos: `x, y, z = posicion` y `c, f = pixel`.",
        "**Tema 3.5**: separar los datos en una parte para aprender y otra para comprobar se escribe así: `aprender, comprobar = ...`.",
        "**Tema 5.3**: el entorno de aprendizaje por refuerzo devuelve de golpe lo que ve el robot, la nota de ese paso y si ha terminado. Se recoge en una sola línea con varias cajas."]),
    "diccionarios": ("Un diccionario traduce un nombre a un dato. Sirve para que el código hable el idioma de las personas, «el índice», y no el de la máquina, «if_mcp». Y es la forma natural de guardar ajustes y medidas con nombre, que es justo lo que hará falta para no perderse cuando tengas docenas de experimentos.", [
        "**Tema 2.1**: las 16 articulaciones, cada una con su nombre, su motor y sus límites.",
        "**Etapa 4**: las lecturas de los cuatro sensores de presión, una por yema, consultadas por el nombre del dedo.",
        "**Tema 5.8**: para comparar dos entrenamientos sin engañarte, guardarás sus ajustes en un diccionario, como `{\"paso\": 0.0003, \"intentos\": 5000}`, junto a sus resultados.",
        "**Tema 10.1**: cada instante de una demostración guardará con nombre la foto, la postura y la orden."]),
    "preguntas": ("Una pregunta de sí o no es la unidad mínima de juicio de un programa. Cada hito del curso es una pregunta: ¿ha llegado el dedo?, ¿está el error por debajo de 5 mm? En el mundo real serán preguntas de seguridad: ¿se está pasando de fuerza? Fíjate también en que las **máscaras** del apartado §mascaras son estas mismas preguntas, hechas a cada píxel de la foto a la vez.", [
        "**Tema 4.4**: ¿resbala la yema? Es una comparación entre dos fuerzas.",
        "**Tema 7.2**: ¿ha cogido el cilindro? Se pregunta tras cada intento y se cuentan los aciertos.",
        "**Tema 14.3**: la parada de emergencia es, en el fondo, una pregunta que se hace muchas veces por segundo: ¿fuerza mayor que el límite, o velocidad mayor que el límite?"]),
    "decidir": ("Con `if` el programa decide. Hay una idea de fondo que conviene tener presente desde ya. Un robot programado a base de `if` hace exactamente lo que alguien previó, y nada más. Este curso existe porque, para una mano con 16 motores, nadie puede prever todos los casos: la mano tendrá que **aprender** sus propias reglas. Aun así, los `if` siguen siendo imprescindibles para la seguridad, para medir y como punto de comparación.", [
        "**Tema 8.5**: coger y colocar piezas con reglas y sin red, con una máquina de estados hecha de `if`: «si me estoy acercando y ya he llegado, cierro la mano».",
        "**Tema 8.6**: una red que aprende a corregir ese programa de reglas.",
        "**Tema 13.3**: comparar con datos reglas, imitación y refuerzo, y elegir el método que mejor funcione.",
        "**Tema 5.1**: quedarse con el mejor intento es un `if`: si esta nota supera a la mejor, la guardas. Tienes un adelanto en el apartado §patrones."]),
    "bucles": ("El bucle es el latido de la robótica. La simulación es un bucle de pasos. El control es un bucle que mira y corrige cientos de veces por segundo. Aprender es un bucle de intentos. Y evaluar es un bucle de pruebas, el «9 de cada 10» de los hitos. Cuando leas un programa de robótica, busca primero sus bucles: te dirán cómo está organizado.", [
        "**Temas 0.2 y 0.3**: mandar una postura a los 16 motores, y comprobarla después, es un bucle de 16 vueltas.",
        "**Tema 2.5**: un bucle de 2.000 vueltas: postura al azar, esperar, foto y guardar.",
        "**Tema 5.3**: el bucle de decisión: mirar, decidir, actuar y recibir una nota, paso a paso.",
        "**Desde la etapa 3**: entrenar una red son bucles dentro de bucles, muchas vueltas a todos los datos. Tienes un adelanto en el apartado §aprender."]),
    "patrones": ("Estos cuatro bucles son el vocabulario básico de cualquier programa que mide o que aprende. Sumar es calcular el error medio. Contar es saber cuántas veces acierta el robot. Llenar una lista es guardar experiencia. Y quedarse con lo mejor es la forma más antigua de aprender: probar, comparar y conservar lo que ha funcionado.", [
        "**Los hitos de todo el curso**: «9 de cada 10 veces» es un contador dividido entre el número de pruebas.",
        "**Tema 5.1**: pulsar un botón probando al azar y quedándose con lo mejor.",
        "**Tema 5.8**: comparar entrenamientos con medias, y saber cuándo una diferencia es suerte.",
        "**En la parte 4 de este cuaderno**: la mano buscará así una postura, mirándose."]),
    "enlinea": ("Esta forma corta es comodidad, no magia: hace lo mismo que un bucle. Pero la usa todo el mundo, así que hay que saber leerla. En los programas de aprendizaje automático sale en casi todas las páginas, para transformar o filtrar listas de datos.", [
        "**Tema 0.2**: las diferencias entre lo que ordenas a los 16 motores y lo que miden sus sensores caben en una línea.",
        "**Tema 2.5**: quitar de los datos las fotos en las que no se ve la yema es una lista en una línea con filtro.",
        "**Tema 5.8**: resumir los resultados de muchos entrenamientos: `[nota(e) for e in entrenamientos]`."]),
    "anidados": ("Recorrer una tabla casilla a casilla es la manera más directa de mirar una foto. Es lenta, pero no tiene ningún truco escondido, y por eso es la mejor para entender qué significa que un ordenador «vea». Detrás de cualquier sistema de visión, hasta del más moderno, hay algo que pasa por todos los puntos de la imagen haciendo la misma pregunta.", [
        "**Tema 0.3**: escribirás tu propio buscador de yemas con dos bucles, uno por filas y otro por columnas. Funciona, pero es unas 50 veces más lento que el que usa NumPy.",
        "**Tema 3.8**: una red convolucional también recorre la foto por zonas. Lo que cambia es que ella aprende qué pregunta hacer.",
        "**Tema 5.4**: una mesa dividida en casillas, en la que se calcula cuánto vale estar en cada una."]),
    "funciones": ("Una función envuelve una idea con un nombre: después ya no piensas en sus líneas, solo en lo que hace. Pero hay algo más profundo. En el curso, casi todo lo importante es una función. Un modelo recibe una orden y devuelve dónde estará la yema. Una **política** recibe lo que ve el robot y devuelve qué hacer. Una **recompensa** recibe lo que ha pasado y devuelve una nota. El aprendizaje automático consiste en encontrar funciones que nadie sabría escribir a mano, ajustando sus números con datos.", [
        "**Tema 0.3**: escribirás tus propias funciones, entre ellas tu buscador de yemas.",
        "**Tema 3.4**: una neurona es una función pequeña, y una red, funciones dentro de funciones.",
        "**Tema 5.5**: la política, la función que decide, será una red.",
        "**Tema 5.10**: la recompensa la escribes tú como función, y si está mal pensada la mano encuentra trampas para sacar buena nota sin hacer la tarea."]),
    "equipo": ("Un robot es un programa grande, y un programa grande solo se entiende si está hecho de piezas pequeñas que se apoyan unas en otras. Cada función se ocupa de una cosa y se fía de las demás. Entregar una función a otra parece raro ahora, pero es la base del aprendizaje: el que entrena recibe «lo que decide» y «lo que puntúa», y los combina sin saber cómo están hechos por dentro.", [
        "**Tema 0.3**: le darás tu buscador de yemas a una función del curso, que lo usará con cada foto de un vídeo.",
        "**Tema 3.4**: una red son funciones dentro de funciones: la salida de una capa entra en la siguiente.",
        "**Tema 5.10**: entrenar a la misma mano con dos recompensas distintas consiste en cambiar la función que se entrega."]),
    "aprender": ("Casi todo el aprendizaje automático cabe en tres palabras: predecir, comparar, corregir. Aquí lo verás con un solo número, y podrás seguir cada cuenta con papel y lápiz. Cuando en la etapa 3 aparezca una red con miles de números, será esto mismo repetido, y sabrás qué está pasando dentro.", [
        "**Tema 3.2**: un modelo tiene números ajustables, y su error se puede medir.",
        "**Tema 3.3**: el descenso de gradiente, con la explicación de por qué se multiplica por `filas`.",
        "**Tema 3.5**: lo mismo con PyTorch y miles de números a la vez.",
        "**En la parte 4 de este cuaderno**: la mano aprenderá así de sus propios intentos."]),
    "errores": ("Programar es, en buena parte, arreglar errores. Los de este apartado son los buenos, porque avisan: Python se para y te dice qué ha pasado y dónde. Los peligrosos son los que no avisan: un programa que funciona pero hace otra cosa, o una red que no aprende sin dar ningún mensaje. Por eso cada tema tiene un hito que **mide** si lo que crees que pasa pasa de verdad.", [
        "**Tema 0.4**: arreglarás tres programas rotos a propósito, uno de ellos de visión, leyendo los mensajes como aquí.",
        "**Etapa 3**: con redes, el error más típico es que los tamaños de dos tablas no encajan. Se lee igual: última línea, tipo y explicación.",
        "**Temas 3.11 y 5.10**: fallos sin mensaje, como entrenamientos que se atascan y manos que hacen trampas. Se descubren midiendo y mirando gráficas."]),
    "repaso": ("Saber qué hace cada pieza no basta para escribir un programa, igual que saber palabras no basta para escribir una carta. Lo que falta es un método. El que ves aquí, decirlo con palabras, resolver a mano un caso pequeño, hacerlo por partes y probar los casos raros, sirve igual para seis líneas que para un robot entero.", [
        "**Tema 0.3**: las dos piezas del hito, la coreografía y el buscador, las escribes tú por partes.",
        "**Tema 1.2**: programarás una caída paso a paso y la compararás con la de MuJoCo: un caso del que ya sabes la respuesta.",
        "**Tema 8.5**: coger y colocar piezas en cadena se construye así: cada fase por separado, probada, y después juntas."]),
    "bibliotecas": ("Nadie programa un robot desde cero. Se apoya en bibliotecas que otros han escrito y probado durante años: tú pones la idea y las unes. Fijar la versión exacta, como `mujoco==4.2.0`, tiene un porqué serio: un resultado que no se puede repetir no vale como prueba.", [
        "**Tema 3.5**: PyTorch, la biblioteca con la que se entrenan las redes neuronales.",
        "**Tema 5.3**: escribirás un entorno en el formato estándar que entienden todas las herramientas de aprendizaje por refuerzo.",
        "**Tema 5.8**: Git, para guardar versiones de tu trabajo, y la costumbre de anotar versiones para que otra persona pueda repetir tus resultados.",
        "**Tema 14.4**: ROS 2, el sistema con el que se pasan mensajes los programas de un robot real."]),
    "objetos": ("Las bibliotecas grandes se organizan en objetos: el modelo de la mano, sus datos, la cámara, y más adelante la red neuronal y el entorno. Cuando sepas leer `objeto.casilla` y `objeto.orden()`, podrás leer el código de cualquier biblioteca. Y fíjate en la cámara. Hoy rellenas tú sus casillas: hacia dónde mira y desde qué distancia. Más adelante la mano tendrá que **averiguar** esos números, mirando.", [
        "**Tema 2.4**: el ojo pasará a formar parte del modelo de la mano, como una pieza más.",
        "**Tema 3.5**: una red de PyTorch es un objeto: `red(entrada)` da su respuesta, y `red.parameters()` son los números que aprende.",
        "**Tema 5.3**: el entorno es un objeto con dos órdenes: `reset()` para empezar y `step(accion)` para dar un paso.",
        "**Tema 7.5**: calibrar la cámara, es decir, descubrir dónde está respecto a la mano, con menos de 2 mm de error."]),
    "numpy": ("NumPy es la herramienta más importante de este cuaderno, porque en robótica todo son tablas de números. Una postura es una fila de 16 ángulos. 2.000 posturas, una tabla de 2.000 × 16. Una foto, una de 360 × 480 × 3. Una red neuronal, unas cuantas tablas de pesos. NumPy hace la cuenta con la tabla entera de golpe, y por eso es rapidísimo.", [
        "**Tema 0.5**: un tema entero de tablas con NumPy, con la foto como tabla.",
        "**Tema 1.4**: el seno y el coseno trabajan en radianes, como MuJoCo.",
        "**Temas 2.4 y 3.6**: llevar un punto del espacio a un píxel, y calcular dónde está la yema a partir de los ángulos. Son cuentas con tablas pequeñas, las **matrices**.",
        "**Tema 3.5**: las tablas de PyTorch se manejan casi igual que las de NumPy. Lo que aprendes aquí sirve tal cual."]),
    "foto": ("Para ti una foto es una mano; para el programa, una tabla de números. Todo el eje de este curso, la mano que se ve a sí misma, consiste en ir de lo segundo a lo primero: de los números a «mi dedo índice está ahí». Saber pedir un píxel, recortar un trozo y no confundir fila con columna es el abecedario de la visión por ordenador.", [
        "**Tema 0.3**: recorrerás una foto entera píxel a píxel.",
        "**Tema 2.4**: cómo un punto del espacio acaba en un píxel concreto.",
        "**Tema 2.5**: 2.000 fotos juntas son una tabla con una dirección más: foto, fila, columna y color.",
        "**Tema 3.8**: la red que aprende a verse recibe exactamente esta tabla."]),
    "mascaras": ("Elegir píxeles con una regla y calcular su centro es visión por ordenador de verdad, la más sencilla que existe. Tiene una gran virtud: puedes leer la regla y saber por qué ha contestado lo que ha contestado. Y un gran defecto: alguien ha tenido que escribirla, y solo vale para lo que esa persona imaginó.", [
        "**Tema 0.2**: comparar fotos restándolas, con la misma trampa del cuentakilómetros esperando.",
        "**Tema 3.8**: una red aprenderá a encontrar las yemas sin reglas de color. El buscador hecho con máscaras será la referencia con la que compararla.",
        "**Tema 7.6**: separar un objeto del fondo con una máscara y hallar su centro con `.mean()`, igual que la yema."]),
    "azar": ("Un robot que solo repite lo que ya sabe no descubre nada. El azar es su manera de probar cosas nuevas, como un bebé que mueve los brazos sin ton ni son. Y la semilla es lo que convierte ese azar en ciencia: permite repetir el experimento exactamente igual y saber si lo que ha cambiado es por tu idea o por la suerte.", [
        "**Tema 0.2**: la mano se reconoce en fotos de posturas movidas un poco al azar.",
        "**Tema 2.5**: el balbuceo motor: 2.000 posturas al azar, cada una con su foto.",
        "**Tema 5.2**: cuándo probar algo nuevo y cuándo aprovechar lo que ya funciona.",
        "**Tema 5.8**: repetir un entrenamiento con varias semillas para no confundir una mejora con un golpe de suerte.",
        "**Tema 6.3**: variar al azar los pesos y los roces del simulador, para que lo aprendido aguante en la realidad."]),
    "graficas": ("Una gráfica deja ver de un vistazo lo que en una lista de números no se ve. Los investigadores miran gráficas a todas horas: si un dedo tiembla, si se pasa de largo, si una red está aprendiendo o se ha atascado. Aprender a leerlas es tan importante como aprender a dibujarlas.", [
        "**Tema 0.5**: la primera gráfica de verdad: el ángulo del dedo frente a la fila donde lo ve la cámara.",
        "**Tema 2.2**: cómo llega un dedo a su meta: rápido, lento o temblando.",
        "**Tema 3.11**: el hito consiste en averiguar la avería de 5 entrenamientos **mirando solo sus gráficas**. Tienes un adelanto al final de este apartado.",
        "**Temas 5.8 y 15.7**: comparar entrenamientos, e informar del desarrollo de tu robot, con gráficas."]),
    "leer": ("La mayor parte del tiempo no escribirás código: leerás el de otros. El de las bibliotecas, el de los ejemplos, el que te escriba un asistente. Quien sabe leer puede comprobar, corregir y aprovechar todo eso. Quien no, solo puede confiar. Por eso este cuaderno le dedica más sitio a leer que a escribir.", [
        "**Todos los temas**: cada cuaderno empieza con su taller, que crece un poco cada vez. Leerás solo lo nuevo.",
        "**Tema 5.6**: el algoritmo PPO, pieza a pieza. Es un programa muy conocido que escribieron otros, y lo leerás entero.",
        "**Tema 5.10**: cuando una mano hace trampas, la causa está escrita en la función de recompensa, a la vista de quien sepa leerla."]),
    "bloque_a": ("Estas líneas preparan el taller igual en cualquier ordenador: la Raspberry, Colab o el que tengas dentro de cinco años. Es la misma idea que fijar versiones: que el resultado se pueda repetir.", [
        "**Tema 5.8**: Git, que aquí solo descarga la mano, lo usarás para guardar las versiones de tu propio trabajo.",
        "**Tema 14.1**: las órdenes de terminal, que aquí van detrás de un `!`, serán tu día a día en un ordenador propio con Linux."]),
    "bloque_b": ("Casi todos los cuadernos del curso empezarán con estas mismas líneas. Cuando entre en juego una biblioteca nueva, se añadirá aquí un `import` más.", [
        "**Tema 3.5**: `import torch`, la biblioteca de redes neuronales PyTorch.",
        "**Tema 14.4**: las bibliotecas para hablar con ROS 2 y con el robot real."]),
    "bloque_c": ("Separar el `modelo`, cómo es la mano, de los `datos`, cómo está ahora, es una idea que te acompañará siempre. Cambiar los `datos` es mover la mano. Cambiar el `modelo` es cambiar la mano misma: sus pesos, sus longitudes, el roce de sus yemas. Aquí cambias los colores de las yemas; más adelante cambiarás cosas mucho más interesantes.", [
        "**Tema 1.1**: escribirás tu propio archivo XML: un mundo con un cubo.",
        "**Tema 3.9**: cambiarás en secreto un dato del modelo de un dedo, y la mano tendrá que notarlo y descubrir el valor nuevo.",
        "**Tema 6.3**: la aleatorización de dominio: cambiar pesos y roces del modelo en cada intento, para que lo aprendido aguante en el mundo real."]),
    "bloque_d": ("La cámara es el sentido que da sentido al curso. Hoy la colocas tú, a mano, rellenando cuatro casillas, y la mano no sabe dónde está su propio ojo. Saberlo es imprescindible para pasar de «veo la yema en el píxel (336, 284)» a «la yema está en este punto del espacio».", [
        "**Tema 2.4**: el ojo irá montado dentro del modelo, y aprenderás cómo un punto del espacio acaba en un píxel. El hito: predecir el píxel de una yema con menos de 2 píxeles de error.",
        "**Tema 7.5**: la calibración mano-ojo: averiguar dónde está la cámara mirando a la mano.",
        "**Tema 14.8**: poner y calibrar una cámara real."]),
    "bloque_e": ("Estas órdenes son los tres verbos de cualquier robot: **actuar** (`ordenar`), **sentir** su propio cuerpo (`angulo_real`) y **ver** (`foto`). El resto del curso consiste en combinarlos cada vez mejor. Primero la mano se mira, después aprende qué orden produce qué foto y, al final, usa ese conocimiento para hacer cosas en el mundo.", [
        "**Tema 2.3**: motores realistas, con ruido y retraso: el sensor deja de ser perfecto.",
        "**Tema 2.5**: el balbuceo: ordenar al azar, sentir y ver, miles de veces.",
        "**Tema 5.3**: estos verbos se convierten en la acción y lo observado de un entorno de aprendizaje.",
        "**Tema 14.6**: lo mismo, con un motor real, comparado con su gemelo simulado."]),
    "bloque_f": ("Esto es visión por ordenador hecha a mano: reglas de color que puedes leer y entender. Funciona porque el mundo simulado es limpio: colores puros, sin sombras y con pegatinas. En el mundo real esas reglas se rompen. Por eso el curso las irá cambiando por redes que aprenden a ver.", [
        "**Tema 0.3**: escribirás tu propio buscador de yemas, píxel a píxel.",
        "**Tema 3.8**: una red convolucional que encuentra las yemas mirando la foto, sin reglas de color.",
        "**Tema 7.6**: encontrar un objeto en la imagen y saber cómo está girado.",
        "**Tema 15.3**: fotos reales, con reflejos, sombras y objetos nuevos."]),
    "bloque_g": ("Estas órdenes son atajos para que P0.1 se lea fácil. En cada etapa nacerán atajos nuevos apoyados en los anteriores. Así se construye un programa grande: capas de funciones pequeñas, cada una apoyada en las de debajo.", [
        "**Tema 0.3**: crearás tus propios atajos, como una coreografía de dedos.",
        "**Tema 8.5**: coger y colocar piezas en cadena se escribirá con atajos como acercarse, coger y dejar, que se apoyan en todo lo anterior."]),
    "hito": ("Fíjate en un detalle del hito: no se fía solo de tu ángulo, también prueba con otros tres que no has elegido tú. Es la idea más importante para evaluar a un robot que aprende: **hay que probarlo en casos que no ha visto**. Si solo lo pruebas con lo que ya conoce, te engañarás.", [
        "**Tema 3.5**: el hito pide menos de 3 mm de error **en posturas nuevas**; acertar en las de entrenamiento no basta. Se llama sobreajuste a aprender de memoria sin entender.",
        "**Tema 5.8**: distinguir la suerte de una mejora de verdad.",
        "**Tema 13.5**: probar con otra física que el robot no ha visto, antes de pasar al robot real."]),
    "proyecto": ("Este proyecto es el curso entero en pequeño. La mano actúa, se mira, guarda lo que ha visto, saca una regla y la usa para conseguir algo que nadie le ha enseñado a hacer. Lo que cambiará de aquí en adelante es el tamaño: más motores, más sentidos, más experiencia y reglas mucho más flexibles que una recta.", [
        "**Tema 2.5**: 2.000 posturas al azar en lugar de 20.",
        "**Temas 3.2 a 3.5**: de una recta con un número a una red con miles.",
        "**Tema 3.7**: llevar la yema a un punto elegido del espacio, no solo a una fila de la foto.",
        "**Tema 5.7**: aprender también de los intentos antiguos, sin tirar ninguno."]),
    "mas_numeros": ("Un simulador, un motor que busca su sitio y una red que aprende hacen lo mismo: miran un número, lo cambian un poquito y vuelven a empezar, miles de veces. Si entiendes una sola vuelta, entiendes las tres cosas.", [
        "**Tema 1.2**: programar tu propia caída y compararla con la de MuJoCo.",
        "**Tema 2.2**: el control PD: elegir la rigidez y el freno para que el dedo llegue sin temblar.",
        "**Tema 2.3**: ponerles a los motores un límite de fuerza.",
        "**Tema 3.11**: reconocer un entrenamiento que se ha descontrolado y escribe `nan`."]),
    "mas_textos": ("MuJoCo no se programa, se describe: un mundo es un texto. Y quien puede fabricar textos con un programa puede fabricar mundos: uno con tres cubos, o mil distintos para que la mano practique.", [
        "**Tema 1.1**: crear un mundo propio y dejar caer un cubo.",
        "**Tema 2.1**: recorrer el cuerpo de la mano a partir de los nombres de sus piezas.",
        "**Tema 2.5**: 2.000 archivos con nombres que se ordenan bien.",
        "**Temas 5.8 y 13.1**: informes con porcentajes y columnas alineadas."]),
    "mas_listas": ("La experiencia de un robot es una lista de intentos. Lo que hace que aprenda no es tenerla, sino lo que haces con ella: ordenarla, quedarte con lo mejor, sacar un puñado al azar, olvidar lo viejo.", [
        "**Tema 5.1**: quedarse con los mejores intentos de una tanda.",
        "**Tema 5.7**: la memoria de experiencia, con sitio para miles de intentos.",
        "**Tema 6.4**: una red que mira las últimas medidas, no solo la de ahora.",
        "**Tema 10.5**: predecir varios movimientos seguidos de golpe."]),
    "mas_diccionarios": ("Cuando un dato tiene partes, y las partes tienen partes, ponerles nombre es lo que evita el caos. Lo que ve el robot, los ajustes de un experimento y el valor de cada casilla son diccionarios.", [
        "**Tema 5.4**: cuánto vale cada casilla de la mesa.",
        "**Tema 5.8**: los ajustes de cada entrenamiento, guardados junto a su resultado.",
        "**Tema 10.1**: cada instante de una demostración, con su foto, su postura y su orden.",
        "**Tema 13.4**: contar los fallos por tipos, para saber por dónde empezar."]),
    "mas_decidir": ("Coger una pieza no es una decisión, son muchas seguidas, y la misma medida significa cosas distintas según la fase: notar un contacto es bueno al cerrar la mano y malo al acercarla. Una máquina de estados pone orden en eso.", [
        "**Tema 7.2**: las fases de una cogida: acercarse, cerrar, levantar.",
        "**Tema 8.5**: coger y colocar piezas en cadena, con reglas y sin red.",
        "**Tema 14.3**: la parada de emergencia, que gana a cualquier fase.",
        "**Tema 16.5**: el robot que arranca, para y avisa desde el autómata de una fábrica."]),
    "mas_bucles": ("Casi todos los entrenamientos del curso, del más pequeño al más grande, tienen la misma silueta: épocas por fuera, lotes por dentro, y en el centro predecir, comparar y corregir. Si reconoces la silueta, un programa de cien líneas se lee en un minuto.", [
        "**Tema 3.3**: la recta que se ajusta sola.",
        "**Tema 3.5**: el mismo bucle, con PyTorch.",
        "**Tema 5.3**: el bucle de un intento, con su tope de pasos.",
        "**Tema 5.6**: PPO, que es un bucle de recoger experiencia con otro de aprender dentro."]),
    "mas_funciones": ("Un programa que entrena recibe dos funciones: la que decide y la que pone la nota. Cambiar una, sin tocar nada más, es cambiar de robot o de tarea. Por eso en aprendizaje las funciones van y vienen como si fueran números.", [
        "**Tema 5.1**: la recompensa, la nota de cada intento.",
        "**Tema 5.5**: la política, que será una red.",
        "**Tema 5.10**: la mano que hace trampas porque la nota estaba mal pensada.",
        "**Tema 8.6**: sumar una función que aprende a otra escrita con reglas."]),
    "archivos": ("Lo que no se guarda, no ha existido. Un robot aprende durante horas, y esas horas acaban en un archivo: las fotos, las órdenes, los pesos de la red. Saber guardarlo bien es poder seguir mañana y poder demostrar lo que has hecho.", [
        "**Tema 0.4**: guardar el trabajo, también las fotos.",
        "**Tema 2.5**: el diario del balbuceo, 2.000 posturas con su imagen.",
        "**Tema 3.5**: guardar la red ya entrenada.",
        "**Tema 10.1**: un conjunto de demostraciones que cualquiera pueda cargar."]),
    "defensas": ("En el simulador todo va bien. En el mundo real los sensores mienten, los cables se sueltan y las piezas no están donde deberían. Un buen programa no es el que nunca falla, sino el que falla de una manera segura y diciendo qué ha pasado.", [
        "**Tema 0.4**: encontrar el fallo de tres programas rotos.",
        "**Tema 3.5**: comprobar las formas antes de entrenar, no después.",
        "**Tema 14.3**: que la parada corte el movimiento pase lo que pase.",
        "**Tema 16.8**: detectar que una red ha empeorado y volver a la anterior."]),
    "clases": ("Hasta ahora has usado objetos hechos por otros. En cuanto entrenes, fabricarás los tuyos: una red es un objeto que recuerda sus pesos; un entorno, uno que recuerda por dónde va el intento; una memoria, uno que recuerda los intentos pasados.", [
        "**Tema 3.4**: tu primera neurona, con sus pesos dentro.",
        "**Tema 3.5**: `class Red(nn.Module)`, la forma de todas las redes de PyTorch.",
        "**Tema 5.3**: tu propio entorno, en el formato que usan todas las herramientas.",
        "**Tema 14.4**: un nodo de ROS 2 también es una clase."]),
    "programas": ("Un cuaderno es perfecto para aprender y para probar, pero un robot no lleva dentro un cuaderno: lleva programas que arrancan solos. Aquí ves el puente, y de paso, los adornos que más asustan al abrir código ajeno.", [
        "**Tema 3.5**: `with torch.no_grad()`, para examinar a la red sin gastar tiempo ni memoria en las cuentas que solo sirven para aprender.",
        "**Tema 5.8**: ajustes con nombre y tipo, y versiones guardadas con Git.",
        "**Tema 6.5**: `@jax.jit`, para simular miles de manos a la vez.",
        "**Tema 14.1**: programas que funcionan igual en otro ordenador."]),
    "formas": ("Una postura, un diario, una foto, un lote de fotos: todo son tablas, y lo que las distingue es la forma. Quien lee las formas entiende un programa de redes aunque no conozca cada orden; quien no las mira pasa horas buscando fallos.", [
        "**Tema 0.5**: la foto como tabla, y las primeras cuentas con ella.",
        "**Tema 2.5**: comprobar que el balbuceo cubre todo el recorrido de cada motor.",
        "**Tema 3.5**: normalizar los datos antes de dárselos a la red.",
        "**Tema 6.5**: miles de manos a la vez: la misma tabla, con una dirección más."]),
    "matrices": ("Una sola operación, multiplicar y sumar, sirve para girar un hueso, para saber en qué píxel se verá una yema y para que una neurona decida. Es la cuenta que las tarjetas gráficas hacen miles de millones de veces por segundo.", [
        "**Tema 2.4**: de un punto del espacio a un píxel de la foto.",
        "**Tema 3.4**: una capa de neuronas es una tabla de pesos.",
        "**Tema 3.6**: dónde está la yema, a partir de los ángulos.",
        "**Tema 10.4**: la atención, que compara instantes con productos escalares."]),
    "lotes": ("Este es el momento en que la mano deja de seguir reglas y empieza a usar su experiencia: muchas fotos de sí misma, cada una con lo que estaba haciendo. Cómo se guardan, se preparan y se separan decide lo que podrá aprender.", [
        "**Tema 2.5**: el balbuceo motor, con 2.000 posturas.",
        "**Tema 3.5**: datos para aprender y datos para examinar.",
        "**Tema 3.8**: de la imagen a la posición de las yemas.",
        "**Tema 10.2**: aprender de las fotos de un experto."]),
    "mirar_mas": ("El color solo funciona mientras haya pegatinas. Para ver de verdad hay que mirar cada punto con sus vecinos, separar una cosa de otra y saber cuál está delante. Estas ideas son las que una red descubrirá por su cuenta.", [
        "**Tema 3.1**: descubrir cuál de las dos manos obedece, mirando qué cambia.",
        "**Tema 3.8**: redes que aprenden sus propios filtros.",
        "**Tema 7.6**: separar un objeto del fondo y saber cómo está girado.",
        "**Tema 15.3**: fotos reales, con reflejos y sombras."]),
    "mas_azar": ("Los sensores tiemblan, los pesos cambian y los robots tienen días buenos y malos. El azar no es un estorbo que haya que esconder: se imita, se mide y se usa. Y saber cuánto puede engañarte la suerte es lo que separa un resultado de una anécdota.", [
        "**Tema 2.3**: motores con ruido y retraso.",
        "**Tema 4.2**: limpiar los sensores sin llegar tarde.",
        "**Tema 5.2**: explorar o aprovechar.",
        "**Tema 6.3**: entrenar en mundos que cambian."]),
    "mas_graficas": ("Una red no te cuenta qué le pasa: hay que mirarla. Cada una de estas gráficas contesta una pregunta distinta, y elegir la adecuada es media respuesta.", [
        "**Tema 3.10**: qué guarda cada neurona, en un mapa de calor.",
        "**Tema 3.11**: averiguar la avería de un entrenamiento solo por sus curvas.",
        "**Tema 5.8**: comparar dos métodos con sus bandas.",
        "**Tema 15.7**: el informe de desarrollo de tu robot."]),
    "entrenar": ("Aquí se juntan casi todas las piezas del cuaderno: datos, tablas, clases, bucles y gráficas. Cuando hayas visto a esta red pequeña aprender el camino de una yema, las grandes serán lo mismo con más números.", [
        "**Tema 3.4**: construir una neurona y una red a mano, con sus derivadas.",
        "**Tema 3.5**: la misma red, con PyTorch.",
        "**Tema 3.10**: abrirla y ver qué ha aprendido cada neurona.",
        "**Tema 5.5**: una red que en lugar de predecir decide."]),
    "entorno": ("Aprender a actuar es distinto de aprender a predecir: lo que haces ahora cambia lo que verás después. Un entorno encierra ese ir y venir en dos órdenes, y gracias a eso cualquier algoritmo puede practicar en cualquier mundo.", [
        "**Tema 5.3**: empujar un cubo decidiendo a cada paso.",
        "**Tema 5.6**: PPO practicando en tu entorno sin saber qué hay dentro.",
        "**Tema 7.7**: una red que lo sabe todo enseña a otra que solo ve y toca.",
        "**Tema 15.4**: la misma forma, con el robot real."]),
    "experimentos": ("El error más caro no es un programa que falla, sino una conclusión equivocada de un programa que funciona. Este apartado es una vacuna: verás a las dos primeras pruebas decir lo contrario de la verdad.", [
        "**Tema 5.8**: comparar dos entrenamientos sin engañarse.",
        "**Tema 5.9**: ¿descubre más la mano curiosa que la que prueba al azar?",
        "**Tema 13.3**: reglas, imitación o refuerzo, decidido con datos.",
        "**Tema 16.8**: saber si la versión nueva es mejor antes de ponerla a trabajar."]),
    "mensajes": ("Un robot real no es un programa, son muchos a la vez, y ninguno conoce a todos los demás. Se avisan. Así se puede cambiar la cámara sin tocar el control, o añadir un vigilante sin que nadie se entere.", [
        "**Tema 14.4**: ROS 2, el sistema de mensajes de los robots.",
        "**Tema 14.5**: controlar 1.000 veces por segundo, sin retrasos.",
        "**Tema 14.8**: cámara, tacto y motores con el mismo reloj.",
        "**Tema 16.5**: hablar con las máquinas de la fábrica."]),
    "mas_mujoco": ("El simulador lo sabe todo de su mundo: qué toca a qué, con cuánta fuerza, cuánto pesa cada pieza. Un robot real no tiene esa suerte. Por eso el curso lo usa de dos maneras: como mundo donde practicar y como solucionario, para comprobar si lo que la mano deduce con sus sentidos es verdad.", [
        "**Tema 2.1**: recorrer las piezas, las articulaciones y los motores de la mano.",
        "**Tema 3.7**: el jacobiano, para llevar la yema a un punto.",
        "**Tema 4.1**: medir contactos y fuerzas en las yemas.",
        "**Tema 6.3**: cambiar los pesos y los roces en cada intento."]),
    "pytorch": ("PyTorch será tu herramienta de cada día desde la etapa 3, y la mayor parte ya la conoces: son tablas. Lo que añade es que se acuerda de cada cuenta para poder repartir la culpa del error, y que sabe usar una tarjeta gráfica.", [
        "**Tema 3.5**: la red que predice dónde estará la yema.",
        "**Tema 3.8**: la que aprende a verse en una foto.",
        "**Tema 5.5**: la que decide.",
        "**Tema 10.5**: la que imita movimientos enteros."]),
    "piezas_sueltas": ("Un idioma no se acaba nunca, pero sus palabras raras son pocas y se repiten. Estas siete son las que más verás en el resto del curso. La última, además, es una idea enorme: decirle al ordenador qué es equivocarse y dejar que busque él.", [
        "**Tema 3.9**: descubrir qué le han cambiado a un dedo, ajustando un modelo a lo medido.",
        "**Tema 8.5**: las fases de un programa de reglas, con nombre.",
        "**Tema 11.5**: decidir en qué orden se montan las piezas.",
        "**Tema 13.4**: contar los fallos por tipos."]),
}

# En la segunda vuelta (parte 5): antes de qué tema conviene leer cada apartado
CUANDO = {
    "mas_numeros": "de la etapa 1; el trozo «Distancias y ángulos», antes del tema 0.4", "mas_textos": "del tema 0.4", "mas_listas": "de la etapa 2",
    "mas_diccionarios": "de la etapa 5", "mas_decidir": "de la etapa 5", "mas_bucles": "de la etapa 3",
    "mas_funciones": "de la etapa 3", "archivos": "del tema 0.4", "defensas": "del tema 0.4",
    "clases": "de la etapa 3", "programas": "de la etapa 3, desde el principio hasta el ejercicio. Lo demás, antes del tema 5.6, donde leerás un programa entero escrito por otros", "formas": "del tema 0.5",
    "matrices": "de la etapa 2", "lotes": "de la etapa 2", "mirar_mas": "de la etapa 3",
    "mas_azar": "de la etapa 2", "mas_graficas": "del tema 0.5", "entrenar": "de la etapa 3",
    "entorno": "de la etapa 5", "experimentos": "de la etapa 5", "mensajes": "de la etapa 14",
    "mas_mujoco": "de la etapa 2", "pytorch": "del tema 3.5", "piezas_sueltas": "de la etapa 5; la última pieza, «Busca tú los números», antes del tema 3.9",
}

# Dónde sigue cada herramienta de la primera vuelta
SIGUE = {
    "numeros": ["mas_numeros"], "variables": ["mas_numeros"], "textos": ["mas_textos"],
    "tipos": ["lotes"], "listas": ["mas_listas"], "repartir": ["mas_listas"],
    "diccionarios": ["mas_diccionarios"], "preguntas": ["mas_decidir"], "decidir": ["mas_decidir"],
    "bucles": ["mas_bucles"], "patrones": ["mas_bucles", "mas_listas"], "enlinea": ["mas_listas"],
    "anidados": ["mirar_mas"], "funciones": ["mas_funciones", "piezas_sueltas"], "equipo": ["mas_funciones", "mensajes"],
    "aprender": ["mas_bucles", "entrenar"], "errores": ["defensas"], "bibliotecas": ["programas"],
    "objetos": ["clases"], "numpy": ["formas", "matrices"], "foto": ["lotes"], "mascaras": ["mirar_mas"],
    "azar": ["mas_azar", "experimentos"], "graficas": ["mas_graficas"], "bloque_c": ["mas_mujoco"], "bloque_d": ["matrices"], "bloque_e": ["mas_mujoco"],
    "bloque_f": ["mirar_mas"], "proyecto": ["entorno"],
}
