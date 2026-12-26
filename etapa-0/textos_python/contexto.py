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
        "**Apartado §proyecto**: la mano buscará así una postura, mirándose."]),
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
        "**Apartado §proyecto**: programarás así la mano que aprendía en P0.1."]),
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
    "bloque_d": ("La cámara es el sentido que da sentido al curso. Hoy la colocas tú, a mano, con cuatro números, y la mano no sabe dónde está su propio ojo. Saberlo es imprescindible para pasar de «veo la yema en el píxel (336, 284)» a «la yema está en este punto del espacio».", [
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
}
