> Esta es la versión del índice que se mantiene al día, desde el 24-12-2026. Se cambia cuando surgen criterios o enfoques nuevos, y cada cambio se anota en el «Registro de cambios» del final. El documento original de claude.ai ya no se actualiza.

# Índice maestro: robótica del desarrollo

2026-12-24 · gregori

Diecisiete etapas y 118 temas llevan desde no haber programado nunca hasta implantar en una fábrica dos brazos con manos LEAP, cámara y tacto. Las 14 primeras etapas (93 temas) son solo simulación en MuJoCo; las tres últimas pasan al robot real y a los clientes.

La idea que lo une todo: no se programa cada gesto línea a línea. El robot prueba, mide lo que ocurre, y esa experiencia cambia su **política**, la regla con la que decide qué hacer.

Lo que te distinguirá de otros expertos es comprender esa mente por dentro. No basta con que la red funcione: sabrás qué percibe, qué ha aprendido, por qué se atasca y cómo ayudarla.

**El eje de todo es la vista.** La mano tiene una cámara que la mira, y aprende sobre sí misma viéndose: qué orden produce qué imagen, qué dedo es cuál y dónde está cada yema. Con ese conocimiento de su propio cuerpo sale después a tocar, empujar y coger cosas del mundo. La cámara aparece en el primer cuaderno y ya no se va.

## El recorrido de un vistazo

*(Figura en el documento original: Mapa del curso: 5 bloques, 17 etapas)*

Cada bloque se apoya en lo que la mano aprendió en el anterior. La tabla dice por dónde vamos y guardará los enlaces a los cuadernos.

| Etapa | Temas | Estado | Cuadernos |
|---|---|---|---|
| 0. El taller | 5 | Cuadernos hechos; falta recorrerla | En la Raspberry, carpeta `etapa-0`. En Colab hay una versión antigua: [P0.1](https://colab.research.google.com/drive/1hST8Fp78BARzNwQ0W93L8oyqxA_Vy4z9) · [C0.1](https://colab.research.google.com/drive/1IWCl16oN9tcIYzuq8BZs4r0YOj8tZZX4) |
| 1. Un mundo con física | 5 | Cuadernos hechos; falta recorrerla | En la Raspberry, carpeta `etapa-1` |
| 2. Se mueve y se ve | 5 | Cuadernos hechos; falta recorrerla | En la Raspberry, carpeta `etapa-2` |
| 3. Se reconoce | 11 | Cuadernos hechos; falta recorrerla | En la Raspberry, carpeta `etapa-3` |
| 4. Se toca | 6 | Cuadernos hechos; falta recorrerla | En la Raspberry, carpeta `etapa-4` |
| 5. Mueve cosas | 11 | Cuadernos hechos; falta recorrerla | En la Raspberry, carpeta `etapa-5` |
| 6. Sujeta | 8 | Completa | En la Raspberry, carpeta `etapa-6` |
| 7. Coge y deja | 8 | Cuadernos hechos; falta recorrerla | En la Raspberry, carpeta `etapa-7` |
| 8. Tiene brazo | 6 | Cuadernos hechos; falta recorrerla | En la Raspberry, carpeta `etapa-8` |
| 9. Usa mecanismos | 5 | Completa | En la Raspberry, carpeta `etapa-9` |
| 10. Aprende mirando | 9 | En marcha: hechos 10.1, 10.2 y 10.3 | En la Raspberry, carpeta `etapa-10` |
| 11. Desmonta y monta | 5 | Sin empezar |  |
| 12. Tiene dos manos | 4 | Sin empezar |  |
| 13. Proyecto en simulación | 5 | Sin empezar |  |
| 14. Del simulador al robot | 8 | Sin empezar |  |
| 15. Aprende en el mundo real | 7 | Sin empezar |  |
| 16. Implantar en la industria | 10 | Sin empezar |  |

## El eje del curso: la mano que se ve a sí misma

Un bebé de tres meses se queda mirando sus propias manos. Las mueve, las ve moverse y, a fuerza de repetirlo, descubre que son suyas y qué orden produce qué movimiento. Este curso copia esa idea: **la relación entre la cámara y la mano es el hilo que une todos los temas**.

```text
            orden a los motores
  la mano ──────────────────────► el cuerpo se mueve
     ▲                                   │
     │                                   ▼
  aprende ◄──── compara lo que ──── la cámara hace
  de ello       quería con lo que   una foto
                ve y siente
```

La mano puede saber cómo está de tres maneras, y el curso las compara siempre:

| Manera | Qué da | Ventaja | Problema |
|---|---|---|---|
| La **orden** | Lo que se pidió a cada motor | Se sabe al instante | No dice lo que ha pasado de verdad |
| El **sensor** del motor | El ángulo real de cada articulación | Exacto y barato | No dice dónde está nada fuera del cuerpo |
| La **cámara** | Una foto: cientos de miles de números de color | Ve el cuerpo y el mundo a la vez | Ningún número de la foto es un ángulo: hay que aprender a leerla |

Aprender a leer esa foto, primero para entender el propio cuerpo y después para actuar sobre los objetos, es lo que hace de este curso un curso de robótica que aprende.

### Cómo crece la vista a lo largo del curso

| Etapas | Qué ve la mano | Qué aprende de lo que ve |
|---|---|---|
| 0 | Fotos de sí misma, con una pegatina de color en cada yema | Que una foto son números; dónde aparece cada yema; reconocer su postura comparando fotos |
| 1 | Cubos, péndulos y muelles; y su propio dedo, de lado | Que la cámara también mide el movimiento del mundo: lo deprisa que cae algo, lo que pesa, dónde tiene el nudillo y cuánto rebota |
| 2 | Su cuerpo, desde un ojo montado en el modelo | Cómo un punto del espacio acaba en un píxel; un diario de órdenes con su foto |
| 3 | Su mano entre otras | Cuál es la suya, porque es la que obedece (3.1); dónde están sus yemas, primero con geometría y luego con una red (3.8) |
| 4 | Lo que ve y lo que toca a la vez | Predecir qué sentirá al tocar lo que ve (4.6) |
| 5 a 7 | Objetos que se mueven cuando los empuja o los coge | Qué cambia en la imagen por su culpa; dónde está y cómo está girado un objeto (7.5, 7.6) |
| 8 a 13 | La escena entera, desde lejos y con dos manos | Planificar con la vista; imitar lo que ve hacer a una persona (10) |
| 14 a 16 | Una cámara real, con ruido, sombras y reflejos | Que lo aprendido con fotos simuladas sirva con fotos reales |

Las pegatinas de color son una ayuda, como los marcadores que se pegan a los actores para grabar sus movimientos. Se quitarán cuando la mano tenga una red capaz de encontrar sus dedos sin ellas. Es un objetivo del tema 3.8 que todavía no está comprobado.

### Una sección fija desde el primer cuaderno

Desde el tema 0.1, todo cuaderno P incluye la sección **Lo que ve la mano**. En ella se compara lo que se ordenó, lo que mide el sensor y lo que ve la cámara, con cifras medidas. Desde el tema 2.5 se le suma la sección «La mente del robot».

## De bebé a adulto: cómo se desarrolla la mente del robot

Este es el hilo del curso. En cada fase el robot gana una manera de percibir y otra de aprender, y tú aprendes a mirar dentro de su red para entender qué ha cambiado.

| Fase | Etapas | Qué percibe | De qué experiencia aprende | Qué comprenderás de su mente |
|---|---|---|---|---|
| Descubre su cuerpo | 2 y 3 | Sus articulaciones y la cámara | Sus propios movimientos al azar | Qué guarda la red de su cuerpo (3.10) y por qué se atasca (3.11) |
| Une los sentidos | 4 | También el tacto | Tocarse y comparar lo que ve con lo que siente | Cómo resume varios sentidos en un mapa interior (4.6) |
| Descubre causa y efecto | 5 | Qué cambia en el mundo cuando actúa | Una nota por intento, todos sus intentos pasados y su curiosidad | Por qué hace trampas (5.10) y cómo imagina (5.11) |
| Agarra y explora | 6 y 7 | Lo que no se ve: peso, roce, forma | Miles de mundos ligeramente distintos | En qué sentido se apoya (6.8) y cómo busca información (7.8) |
| Encadena habilidades | 8 y 9 | La escena entera y una meta | Lo que ya domina | Qué reutiliza y qué olvida (9.4 y 9.5) |
| Imita y perfecciona | 10 | Lo que hace otra persona | Demostraciones, correcciones y mucha práctica | Cómo pasa de acertar a tener soltura (10.9) |
| Aprende un oficio | 11 a 13 | Piezas, holguras y dos manos a la vez | Todo lo anterior, combinado | Qué método conviene a cada tarea (13.3) |
| Trabaja en el mundo real | 14 a 16 | Sensores reales, con ruido y sombras | Su trabajo diario, dentro de límites seguros | Su informe de desarrollo completo (15.7) |

El bebé es una guía para ordenar el aprendizaje, no una descripción exacta. Una red no siente ni comprende como una persona, y cada cuaderno dirá dónde se rompe la comparación.

Desde el tema 2.5, cada cuaderno P incluye una sección fija, **La mente del robot**, con cinco preguntas:

1. ¿Qué percibe y qué se le escapa?
2. ¿Qué cree sobre su cuerpo y su entorno?
3. ¿Cómo decide?
4. ¿Qué ha cambiado dentro de la red al aprender?
5. ¿Qué ayuda necesita ahora: mejores sentidos, otra experiencia, otra recompensa o más práctica?

Las respuestas salen de pruebas hechas a la red, no de impresiones.

La programación línea a línea no desaparece. Se usa para lo que no debe improvisarse, como la seguridad, y como referencia contra la que medir a la red (8.5).

## Qué podrás enseñar al acabar cada bloque

Hablar de tú a tú con un ingeniero exige trabajos que se puedan examinar. Cada bloque deja uno.

| Bloque | Qué sabrás hacer | Trabajo que lo demuestra |
|---|---|---|
| I. Conocerse | Simular, calibrar y controlar una mano, y entrenar una red sencilla | La mano que descubre un cambio en su cuerpo y se corrige (3.9), con su red abierta y explicada (3.10) |
| II. Aprender de la experiencia | Entrenar y evaluar políticas por refuerzo | Una política que coge mirando y tocando (7.7), y la prueba de en qué sentido se apoya (6.8) |
| III. Trabajar | Elegir entre reglas, refuerzo e imitación con datos | Una red que supera al experto que la enseñó (10.7) y pule su gesto (10.9) |
| IV. Fabricar | Diseñar un puesto con dos brazos en simulación | Cilindros en tarros, con su tasa de fallos medida (13.3 y 13.4) |
| V. El mundo real | Llevar una solución a un cliente, con seguridad y números | El informe de desarrollo de tu robot (15.7) y un piloto entregado según un protocolo (16.10) |

## Cómo usar este índice

Cada tema tiene un número fijo, dos cuadernos (tres en la etapa 0) y un hito. El número no cambia nunca: si dentro de un año hablamos del 5.1, seguirá siendo pulsar un botón.

- **Cuaderno P, práctica.** Se ve el resultado, se entrena la mano y se mide. Es el que se ejecuta en Colab. Ejemplo: P5.1.
- **Cuaderno C, ciencia.** Explica qué ha pasado al nivel de un ingeniero, bajando hasta el álgebra o el cálculo más elemental. Ejemplo: C5.1.
- **Cuaderno Py, Python.** En los temas de la etapa 0: enseña con calma, en ratos de una hora como mucho, las piezas de Python que acaban de salir en P. Al final de la etapa, Py0.5b abre el código del taller y programas tú la mano que aprende.
- **Hito.** Una cifra que el propio cuaderno P calcula e imprime al final, siempre con casos que la mano no ha visto al entrenar. Es la prueba de que la mano ha aprendido y, desde el 0.2, pide también una parte escrita por ti.
- **«✏ Tu turno» y «¿Te acuerdas?».** Ejercicios cortos con corrector dentro de cada cuaderno, y tres preguntas de repaso al empezar.

El recorrido de un tema es siempre el mismo:

1. Hacer P entero, hasta el hito: ver la mano, tocarla y medir.
2. En la etapa 0, hacer Py: practicar el Python que acaba de salir.
3. Leer C: la intuición y las matemáticas de lo que has visto.
4. Pasar al siguiente tema, mejor otro día.

Los apartados «Por dentro», con el código de la celda del taller, son de consulta. Se leen cuando hay curiosidad, no antes de seguir.

No se pasa de etapa con algún hito obligatorio sin cumplir, porque la siguiente reutiliza lo aprendido. Los temas marcados como «opcional» se pueden saltar sin romper nada.

La columna «Se apoya en» dice qué temas necesitas antes. Ningún tema usa una idea que no se haya enseñado en uno anterior, y ninguno presenta más de dos ideas grandes a la vez. Si algo no se entiende, esa columna indica a dónde volver.

## Bloque I. Conocerse

Aquí se levantan los cimientos: programación, matemáticas y física desde cero, siempre con la mano delante. Al terminar, la mano sabe cuál es su cuerpo y siente lo que toca.

### Etapa 0. El taller

Para quien no ha programado nunca. En el primer cuaderno la mano se mueve y **aprende**; en el último, ese aprendizaje lo programas tú. Entre los dos está todo lo que hace falta para entenderlo.

| Cuaderno de Python | Qué enseña | Va después de |
|---|---|---|
| Py0.1 | Escribir en pantalla, cuentas, variables y textos | P0.1 |
| Py0.2 | Tipos de datos, listas y diccionarios | P0.2 |
| Py0.3 | Decidir, repetir y crear funciones; un programa que aprende | P0.3 |
| Py0.4 | Leer errores, construir un programa, bibliotecas y objetos | C0.3 |
| Py0.5a | NumPy, fotos, máscaras, azar y gráficas | C0.4 |
| Py0.5b | El taller de P0.1 línea a línea, y programar la mano que aprende | C0.5 |

En los temas 0.4 y 0.5 el cuaderno de Python va antes que P, porque P se apoya en él.

| Tema | Práctica (P) | Ciencia (C) | Hito | Se apoya en |
|---|---|---|---|---|
| 0.1 | Abrir el cuaderno, ver a la mano mover los dedos, mirarla con su ojo y verla aprender: practica 20 veces y acierta sitios nuevos de su foto | Qué es un simulador: el tiempo cortado en pasos de 2 milésimas; la cámara observa sin cambiar nada, y una foto tiene muchísimos más números que el estado | Un dedo se mueve al ángulo que tú escribes, y la cámara encuentra su yema | Nada |
| 0.2 | Variables y listas: guardar una postura, mandarla a los 16 motores y reconocerla en la foto | Números, negativos, decimales, orden de las operaciones y unidades; el color como tres números | La mano adopta tres posturas guardadas con nombre, una inventada por ti, y se reconoce en ellas viéndose en 9 de cada 10 fotos con los motores algo cambiados | 0.1 |
| 0.3 | Bucles, condiciones y funciones: una coreografía de dedos, y un buscador de yemas escrito por ti que recorre la foto píxel a píxel | Letras que guardan números: qué es una ecuación y cómo se despeja | Secuencia de 5 posturas, con una tuya; tu buscador, con sus líneas clave escritas por ti, encuentra las yemas visibles a menos de 2 píxeles del que trae el curso | 0.2 |
| 0.4 | Arreglar tres programas rotos: uno da error, otro mueve mal la mano sin avisar y otro confunde la piel con una yema. Guardar el trabajo y el primer diario de la mano: qué sintió y qué vio | Potencias, raíces, proporciones y porcentajes: la distancia entre dos puntos de la foto, y a qué distancia está una yema según lo que ocupa | Los tres programas, uno de ellos de visión, arreglados por ti y probados con posturas nuevas; el diario se recuerda desde su archivo | 0.2, 0.3 |
| 0.5 | El retrato de la mano: mover cada motor de punta a punta, guardarlo en una tabla de NumPy y dibujar qué siente y qué ve | Funciones, gráficas y pendientes; la mejor recta para unos datos, y acertar entre dos recuerdos | Gráfica del recorrido de los 16 motores y de dónde ve la cámara cada yema; con ella se predice dónde se verá con órdenes no probadas, a menos de 5 píxeles en 30 de 32 | 0.3, 0.4 |

**Técnica profesional:** cuadernos reproducibles, que dan el mismo resultado a cualquiera.

### Etapa 1. Un mundo con física

Antes de entender una mano hay que entender un cubo que cae. Cada idea de cálculo aparece como algo que se ve moverse, y en cada tema la mano aprende algo **mirando**: del mundo en los tres primeros, y de sí misma en los dos últimos. Aquí ya no hay cuadernos Py.

| Tema | Práctica (P) | Ciencia (C) | Hito | Se apoya en |
|---|---|---|---|---|
| 1.1 | Crear un mundo propio, dejar caer un cubo y medir con el ojo lo deprisa que va | Posición y velocidad; la derivada como «rapidez con que algo cambia» | La velocidad calculada coincide con la del simulador (1 % de margen); con dos fotos, el ojo la acierta de cerca | 0.1, 0.5 |
| 1.2 | Programar tu propia caída, paso a paso, sin MuJoCo; con ella, la mano imagina dónde estará el cubo | La integral como suma de trocitos; aceleración | Tu caída coincide con la de MuJoCo (1 % de margen), y la mano aprende la gravedad de planetas que no conoce viendo una caída | 0.3, 1.1 |
| 1.3 | Empujar cubos de distinto peso, y averiguar cuánto pesan mirando cómo responden | Fuerza, masa, peso y las leyes de Newton | Se predice la aceleración antes de empujar (2 % de margen); la mano pesa mirando cubos desconocidos (5 %) | 0.3, 1.1, 1.2 |
| 1.4 | Un péndulo, y el índice visto de lado, que es otro | Ángulos, grados y radianes, seno y coseno | Se predice dónde está la punta del péndulo para cualquier ángulo; con dos fotos, la mano predice dónde se verá su yema (4 píxeles) | 0.3, 0.5, 1.1, 1.3 |
| 1.5 | Un muelle con freno; el índice busca el suyo mirándose | Oscilar, frenar y quedarse quieto; el amortiguador; por qué explota un simulador y qué hace un retraso | Se elige el freno justo para que no rebote; la mano elige el de su índice, con una carga que no conoce, solo mirando | 1.2, 1.3, 1.4 |

**Técnica profesional:** construir y comprobar un modelo de simulación.

### Etapa 2. Se mueve y se ve

La mano prueba posturas delante de una cámara y guarda lo que ve junto a lo que ordenó. Ese diario es su primera experiencia.

| Tema | Práctica (P) | Ciencia (C) | Hito | Se apoya en |
|---|---|---|---|---|
| 2.1 | Recorrer el cuerpo de la mano: piezas, articulaciones y motores | Grados de libertad y sistemas de referencia | Se mueve y se nombra cada una de las 16 articulaciones; mirándose, la mano adivina cuál se ha movido | 1.1, 1.4 |
| 2.2 | Pedir una postura y ver cómo llega: rápida, lenta o temblando | Control PD: un muelle hacia la meta y un freno contra el rebote | Error menor de 0,05 radianes (unos 3 grados), sin oscilar, en posturas que no ha practicado; la mano se ajusta sola y el ojo dice cuándo está quieta | 1.5, 2.1 |
| 2.3 | Hacer los motores más realistas: con límite de fuerza, retraso y ruido | Qué separa un motor real de uno ideal | Se mide cuánto empeora 2.2 y se vuelve a ajustar; la mano averigua cuánto tarda su ojo | 1.3, 1.5, 2.2 |
| 2.4 | Montar el ojo dentro del modelo de la mano y grabarla | Cómo un punto del espacio acaba en un píxel: la cámara oscura y la proyección | Se predice el píxel de una yema con menos de 2 píxeles de error, y se distingue si está tapada o fuera de la foto | 0.5, 1.4, 2.1 |
| 2.5 | Balbuceo motor: 2.000 posturas al azar, guardadas con su imagen | Azar, probabilidad, media, desviación y qué es un buen conjunto de datos | Datos completos y repartidos por todo el recorrido de los dedos; con ellos, la mano lleva sus yemas a donde quiere verlas (2 píxeles) | 0.4, 0.5, 2.2, 2.4 |

**Técnica profesional:** control de motores y registro ordenado de datos.

### Etapa 3. Se reconoce

La mano descubre cuál es la suya y construye un modelo de su cuerpo. La primera red neuronal se monta pieza a pieza, en cuatro temas: medir el error, bajarlo, enlazar neuronas y usar PyTorch.

| Tema | Práctica (P) | Ciencia (C) | Hito | Se apoya en |
|---|---|---|---|---|
| 3.1 | Hay dos manos en la imagen: descubrir cuál obedece | Correlación, y por qué actuar distingue causa de casualidad | Acierta en al menos 48 de 50 pruebas, incluidas aquellas en que **ninguna** de las dos es la suya | 2.4, 2.5 |
| 3.2 | Predecir un movimiento con una recta | Un modelo tiene números ajustables; cómo se mide su error | La recta predice mejor que la media, en casos nuevos y en vivo | 0.4, 0.5, 2.5 |
| 3.3 | Que la recta se ajuste sola, paso a paso | Descenso de gradiente: bajar la cuesta del error con derivadas | Llega al mismo error que la mejor recta posible | 1.1, 3.2 |
| 3.4 | Construir una neurona y una red pequeña a mano | Neurona, pesos y regla de la cadena: repartir la culpa del error | La red aprende una curva que la recta no puede | 3.3 |
| 3.5 | La misma red con PyTorch: de la orden a la posición de la yema | Entrenar y probar con datos distintos; sobreajuste | Menos de 3 mm de error en posturas nuevas, con 500 balbuceos | 2.5, 3.4 |
| 3.6 | Calcular lo mismo con geometría y compararlo con la red | Vectores, matrices y rotaciones: la cinemática directa | Coincide con MuJoCo (0,1 mm de margen) en los cuatro dedos, y el esqueleto calculado cae encima de la foto | 0.5, 1.4, 2.1, 2.4 |
| 3.7 | Llevar la yema a un punto elegido | Jacobiano, mínimos cuadrados y cinemática inversa | Error medio menor de 5 mm en 100 puntos. Y sin plano: solo mirándose, con el ojo movido de sitio, lleva la yema a un píxel (3 píxeles) | 1.1, 2.3, 2.4, 3.2, 3.6 |
| 3.8 | Verse de verdad: de la imagen a la posición de las yemas | Redes convolucionales: buscar formas por zonas | Menos de 10 mm con un dedo y menos de 20 mm con la mano entera; con menos luz, menos de 15 | 2.4, 3.5, 3.6 |
| 3.9 | Cambiar un dedo en secreto y que la mano lo note y se corrija | Identificación de parámetros: ajustar un modelo a lo medido | Acierta dedo, hueso y longitud (menos de un 5 % de error) en cuatro operaciones secretas, y no da falsa alarma en una quinta que no lo es | 2.3, 3.1, 3.6, 3.7 |
| 3.10 | Abrir la red del dedo: apagar neuronas una a una y ver qué deja de saber | Lesiones y sondas: qué información guarda cada capa, aunque nadie se la enseñara | Se localiza dentro de la red la articulación anterior a la yema, con menos de 5 mm de error **y el doble de bien que el mejor control** (leerla en las órdenes o en una red sin entrenar) | 3.1, 3.4, 3.5, 3.6 |
| 3.11 | Estropear un entrenamiento a propósito y curarlo | Por qué una red aprende, se atasca o se descontrola: tamaño del paso, arranque y escala de los datos | Se identifica la avería de 5 entrenamientos mirando solo sus gráficas, y un médico automático escrito por el alumno acierta 11 de 12 nuevos | 3.3, 3.4, 3.5 |

**Técnica profesional:** calibración e identificación de un robot, lo primero que se hace con uno nuevo.

### Etapa 4. Se toca

El modelo de la mano no trae tacto: se lo ponemos en las yemas.

| Tema | Práctica (P) | Ciencia (C) | Hito | Se apoya en |
|---|---|---|---|---|
| 4.1 | Añadir sensores de presión a las cuatro yemas | Contacto y fuerza normal, la que empuja en perpendicular | Mide el peso de un objeto con menos de un 5 % de error, dice dónde está con los ojos cerrados y lo repite con otra piel | 1.3, 2.4, 3.2 |
| 4.2 | Ensuciar los sensores con ruido y recuperar la señal | Filtros: de la media móvil al filtro de Kalman | Reduce el ruido a la cuarta parte sin añadir más de 50 milisegundos de retraso | 1.2, 2.5, 4.1 |
| 4.3 | Autotoque: el pulgar busca la yema de cada dedo | Unir dos sentidos que no siempre coinciden | Toca las tres yemas, 9 de cada 10 veces, después de un golpe en el pulgar que ha tenido que corregir sola, también casi a oscuras | 3.7, 3.9, 4.1, 4.2 |
| 4.4 | Deslizar una yema y descubrir cuándo resbala | Fricción y su cono | El ángulo de resbalón coincide con la teoría (1 grado de margen) en seis materiales nuevos, y con él sujeta sin apretar más de vez y media lo necesario | 1.4, 4.1, 4.2 |
| 4.5 | Apretar con una fuerza elegida, ni más ni menos | Control de fuerza e impedancia: ser un muelle blando o duro | Mantiene 1 newton, con un margen de 0,2, durante 5 segundos, contra una mesa, una esponja y un globo que se mueven | 1.5, 2.2, 3.7, 4.1, 4.4 |
| 4.6 | Un mapa interior del cuerpo: predecir qué sentirá al tocar lo que ve | Representación interna: resumir vista, tacto y postura en pocos números | Predice el contacto antes de que ocurra, en 9 de cada 10 casos nuevos, cuando toca y cuando no, con un mapa de dos números | 3.8, 3.10, 4.1, 4.2, 4.3 |

**Técnica profesional:** control de fuerza, que evita romper piezas.

## Bloque II. Aprender de la experiencia

Es el corazón del curso. A partir de aquí nadie le dice a la mano cómo hacer las cosas: se le dice qué se busca, y ella cambia su comportamiento según lo que le pasa.

### Etapa 5. Mueve cosas

El aprendizaje por refuerzo se construye en siete peldaños, de probar al azar a reutilizar cada intento del pasado. Cuatro temas más enseñan a medirlo bien, a despertar su curiosidad, a descubrir por qué falla y a dejar que imagine.

| Tema | Práctica (P) | Ciencia (C) | Hito | Se apoya en |
|---|---|---|---|---|
| 5.1 | Pulsar un botón probando al azar y quedándose con lo mejor | Recompensa: la nota de cada intento; valor esperado | Lo pulsa 95 de cada 100 veces, en tres timbres nuevos y empezando sin saber nada | 2.2, 2.5, 4.1 |
| 5.2 | Girar un mando hasta un ángulo pedido | Explorar lo nuevo o aprovechar lo que ya funciona | Error medio menor de 5 grados, con dos manos que empiezan de cero | 5.1 |
| 5.3 | Empujar un cubo y decidir a cada paso, no de una vez | Estado, acción y recompensa (proceso de decisión de Markov) | Entorno propio, en el formato que usan todas las herramientas: lo aprueba el examinador oficial, y los premios cuentan la verdad | 0.3, 4.4, 5.1 |
| 5.4 | El mismo cubo en una mesa de casillas: aprender cuánto vale cada una | Valor, descuento y ecuación de Bellman | Encuentra el camino más corto desde cualquier casilla | 5.1, 5.2, 5.3 |
| 5.5 | Una red que decide y se corrige con su propia experiencia | Política y gradiente de política | Cinco entrenamientos distintos superan, los cinco, a la mejor mano que no mira | 3.3, 3.5, 5.1, 5.3 |
| 5.6 | Unir 5.4 y 5.5: el algoritmo PPO, pieza a pieza | Ventaja: hacerlo mejor de lo esperado; cambios pequeños y seguros | Dos manos dejan el cubo a menos de 1 cm, 8 de cada 10 veces | 5.4, 5.5 |
| 5.7 | No tirar nada: aprender también de los intentos antiguos | Memoria de experiencia y el algoritmo SAC | Iguala a PPO con la sexta parte de intentos | 2.5, 5.4, 5.6 |
| 5.8 | Comparar dos entrenamientos sin engañarse y guardar versiones con Git | Suerte o mejora: intervalos de confianza y pruebas quitando piezas | Informe que otra persona puede repetir desde una copia, con un método que no ve diferencias donde no las hay | 0.4, 2.5, 5.6 |
| 5.9 | Curiosidad: la mano elige sola qué probar | Recompensa interna: premiar lo que aún no sabe predecir | La curiosa que menos descubre supera al azar que más, con los mismos intentos | 3.2, 5.6, 5.8 |
| 5.10 | La mano hace trampas: consigue la nota sin hacer la tarea | Diseñar recompensas y diagnosticar: ¿falla lo que percibe, lo que explora o lo que se le premia? | Se encuentra y corrige la causa en 4 entrenamientos fallidos, y el mismo médico acierta con 3 nuevos y con una mano sana | 3.11, 5.1, 5.6, 5.8 |
| 5.11 | Imaginar antes de actuar: la mano ensaya en su cabeza | Modelo del mundo: aprender qué pasará si hago esto, y cuándo no fiarse | Empuja el cubo hasta la marca con la mitad de intentos reales que 5.7, y sabe cuándo no fiarse de lo que imagina | 3.4, 4.6, 5.3, 5.7, 5.9 |

**Técnica profesional:** aprendizaje por refuerzo con PPO y SAC, bien medido.

### Etapa 6. Sujeta

Ahora el objeto se puede caer, y la mano tiene que notar lo que la cámara no ve: el peso y el roce.

| Tema | Práctica (P) | Ciencia (C) | Hito | Se apoya en |
|---|---|---|---|---|
| 6.1 | Sujetar un cubo y poner la mano boca abajo | Par y equilibrio: fuerzas y giros suman cero | Lo sujeta 9 de cada 10 veces | 3.6, 4.4, 5.2 |
| 6.2 | Comparar agarres buenos y malos | Cierre de fuerza: aguantar empujones desde cualquier lado | La nota teórica del agarre acierta cuál aguanta más en 75 de cada 100 parejas claras | 4.4, 6.1 |
| 6.3 | Entrenar con pesos y roces que cambian en cada intento | Aleatorización de dominio: variar el simulador a propósito | Aguanta empujones con pesos y roces que no ha visto | 4.4, 4.5, 5.6, 5.8 |
| 6.4 | Una red con memoria que adivina el peso por cómo se mueve | Lo que no se ve se deduce del pasado: redes recurrentes | Pierde menos de la mitad de euros que la mano sin memoria, y se le escapa como mucho 1 caja vacía de cada 5 | 3.5, 4.2, 6.3 |
| 6.5 | Repetir 6.1 con miles de manos a la vez | Cómo reparte el trabajo una tarjeta gráfica (GPU) | Repartidas entre los núcleos dan el mismo resultado, número a número, en menos de 7 décimas partes del tiempo | 0.5, 5.6 |
| 6.6 | Girar un cubo sobre la palma, sin soltarlo | Orientación en 3D, cuaterniones y dificultad creciente | Una vuelta completa, 8 de cada 10 veces | 3.6, 6.3, 6.5 |
| 6.7 (opcional) | Llevar el cubo a una orientación pedida | Entrenamientos largos y recompensas compuestas | Cumple 85 metas de cada 100, 40 más que la de 6.6 en la misma prueba, y no menos que un freno puesto a ojo | 6.4, 6.6 |
| 6.8 | Taparle un sentido o borrarle la memoria mientras sujeta | Abrir una política: en qué sentido se apoya en cada instante | Se predice qué lesión la hará fallar, y se acierta en 8 de cada 10 | 3.10, 4.1, 5.8, 6.4 |

**Técnica profesional:** aleatorización de dominio y entrenamiento en paralelo.

### Etapa 7. Coge y deja

Una muñeca libre lleva la mano hasta los objetos. Aquí llega el vaso de agua.

| Tema | Práctica (P) | Ciencia (C) | Hito | Se apoya en |
|---|---|---|---|---|
| 7.1 | Mover la muñeca y acercar la mano sin chocar | Transformaciones en el espacio y trayectorias suaves | Llega sin tocar nada, 95 de cada 100 veces, en 200 mesas nuevas | 1.1, 3.6, 6.6 |
| 7.2 | Coger de la mesa cilindros de 30, 50 y 70 mm | Las fases de una cogida | 9 de cada 10 con cada tamaño, en 200 pruebas, midiéndolos ella; y 8 de cada 10 con dos tamaños que no ha practicado | 5.6, 5.8, 6.2, 7.1 |
| 7.3 | Dejar el objeto en su sitio, de pie y sin golpe | Energía, impacto y amortiguación | De pie, a menos de 1 cm de la marca y sin golpe, 9 de cada 10 veces, con una mesa que no está donde ella cree | 1.2, 1.3, 4.5, 7.2 |
| 7.4 | El vaso: vacío, lleno y con un contenido que se mueve | Centro de masas y fuerza mínima para que no resbale | Lo lleva sin inclinarlo más de 10 grados, sin abollarlo y sin derramar, 9 de cada 10 veces, y tarda la cuarta parte menos que yendo siempre despacio | 6.1, 6.4, 7.2 |
| 7.5 | Averiguar dónde está la cámara respecto a la mano | Calibración de cámara y calibración mano-ojo | Error menor de 2 mm sobre la mesa, con tres ojos colocados de otra manera | 2.4, 3.7, 7.1 |
| 7.6 | Encontrar un objeto en la imagen y saber cómo está girado | Separar objeto y fondo, profundidad y estimación de la postura | Error menor de 5 mm y 5 grados, las dos cosas a la vez, en 90 de cada 100 piezas nuevas | 3.8, 6.6, 7.5 |
| 7.7 | Coger mirando: una red que lo sabe todo enseña a otra que solo ve y toca | Maestro y alumno: destilar una política | Pierde menos de 10 puntos de acierto respecto al maestro | 5.6, 6.4, 7.2, 7.6 |
| 7.8 | Palpar para saber: tocar, girar y levantar un objeto para averiguar cómo es | Percepción activa: moverse para reducir la duda | Acierta la pieza 95 de cada 100 veces, con dos tercios de los toques de una exploración al azar, o menos | 5.9, 5.11, 6.4, 7.7 |

**Técnica profesional:** calibrar cámaras y localizar piezas con visión.

## Bloque III. Trabajar

La mano se monta en un brazo industrial y aprende tareas con varios pasos. También aprende el método clásico, para saber cuándo una red merece la pena.

### Etapa 8. Tiene brazo

Usamos el modelo del UR5e, un brazo de seis articulaciones de Universal Robots, también en MuJoCo Menagerie.

| Tema | Práctica (P) | Ciencia (C) | Hito | Se apoya en |
|---|---|---|---|---|
| 8.1 | Montar la mano en el brazo y explorar hasta dónde llega | Espacio de trabajo; varias posturas para un mismo punto | Un mapa aprendido que acierta en 95 de cada 100 sitios; y va bien a todas las fichas a las que dice que llega | 3.6, 7.1 |
| 8.2 | Llevar la mano a cualquier postura sin sacudidas | Singularidades y cinemática inversa estable | Error menor de 2 mm y sin saltos en 100 recorridos, con motores y física; y a la primera elige un lado limpio 20 veces más que al azar, de cada 100 | 3.7, 8.1 |
| 8.3 | Ir de un punto a otro esquivando obstáculos | Planificación de caminos por muestreo | 95 de 100 viajes entre cajas que no conocía: las mira, se las imagina y no toca ninguna; y de los difíciles, saca más de memoria que a tientas | 2.5, 7.1, 8.2 |
| 8.4 | Mover el brazo con carga sin perder precisión | Dinámica: inercia y compensación de la gravedad | Nunca se desvía 5 mm, ni en marcha ni al llegar, en 30 viajes con 0, 1, 2 o 3 kilos que tiene que sopesar ella | 1.3, 3.7, 6.1, 7.3 |
| 8.5 | Coger y colocar piezas en cadena, con reglas y sin red | Máquinas de estados, tiempo de ciclo y tasa de fallos | 20 piezas seguidas sin un fallo, aunque a una de cada cuatro se la muevan mientras la coge; se anotan tiempo y fallos | 7.2, 7.5, 7.6, 8.3, 8.4 |
| 8.6 | Una red que aprende a corregir el programa de reglas | Política residual: aprender solo lo que falta | Con la bandeja torcida, 90 de cada 100 y al menos 15 más que las reglas solas; y con la bandeja plana no estropea nada | 5.7, 8.5 |

**Técnica profesional:** coger y colocar con planificación clásica, la referencia que toda red debe superar.

### Etapa 9. Usa mecanismos

Cada mecanismo obliga a moverse por un camino concreto, y forzarlo lo rompe.

| Tema | Práctica (P) | Ciencia (C) | Hito | Se apoya en |
|---|---|---|---|---|
| 9.1 | Abrir y cerrar un cajón | Restricciones: qué movimientos permite un mecanismo | 9 de cada 10 cajones que salen hacia un lado que no se ve: abrir, cerrar y repetir de memoria, sin pasar de 30 newtons | 4.5, 8.4, 8.5 |
| 9.2 | Accionar una palanca y abrir una puerta con manilla | Brazo de palanca, trabajo y energía | 9 de cada 10 puertas en posiciones nuevas: 60 grados sin pasar de 30 newtons, diciendo sin mirar de qué lado está la bisagra y cuánto se ha abierto, y de memoria la manilla a la primera | 6.1, 7.3, 8.6, 9.1 |
| 9.3 | Desenroscar y enroscar la tapa de un tarro | La hélice; soltar y volver a agarrar | 8 de cada 10 tarros nuevos: quita la tapa, la deja de pie, la vuelve a poner y la aprieta, sin pasar de 50 newtons, y acierta cuántas vueltas tiene la rosca | 4.4, 5.6, 7.2, 9.1 |
| 9.4 | Una sola red para todos los mecanismos | Aprender con metas y varias tareas; por qué se olvida lo anterior | Una sola red iguala a las cuatro separadas, con 5 puntos de margen en cada mecanismo, para abrir y para cerrar; repasando no olvida; y con la mano abre 16 de 20 | 5.7, 5.8, 9.1, 9.3 |
| 9.5 | Aprender un mecanismo nuevo a partir de los que ya domina | Transferencia: qué parte de lo aprendido sirve y cuál estorba | Aprende a abrir una compuerta de máquina con la mitad de intentos que empezando de cero; con la mano, sin golpes de más de 50 newtons; abre 8 de 10 nuevas, y no olvida lo anterior | 4.6, 5.8, 9.4 |

**Técnica profesional:** redes que reciben la meta como dato, y pruebas para que lo nuevo no estropee lo anterior.

### Etapa 10. Aprende mirando

Probar a ciegas no basta en tareas largas. Ahora la experiencia también llega de fuera: demostraciones y correcciones de una persona.

| Tema | Práctica (P) | Ciencia (C) | Hito | Se apoya en |
|---|---|---|---|---|
| 10.1 | Crear y guardar 50 demostraciones, con programas y con tu propia mano | Teleoperación: pasar el gesto de una mano humana a la del robot | Un conjunto de 50, con al menos tres hechas con el ratón, que se carga solo con el archivo y se repite clavado; y con piezas en sitios nuevos, repetir la que más se parece acierta 12 de 20 | 2.5, 3.7, 7.1, 8.5 |
| 10.2 | Copiar lo que hizo el experto, sin más | Clonación de conducta y por qué los errores se acumulan | Se mide cuánto cae el acierto al alargar la tarea, con tres redes y sin que pueda ser suerte | 2.5, 3.5, 10.1 |
| 10.3 | Corregir al robot justo cuando se equivoca | Datos donde hacen falta: el método DAgger | Supera a 10.2 con los mismos minutos de maestro, en 24 piezas nuevas y con dos redes por bando, sin que pueda ser suerte | 5.3, 10.2 |
| 10.4 | Una red que decide a qué instantes hacer caso | Atención y transformadores, desde el producto escalar | Supera a la red con memoria de 6.4 en una tarea larga | 3.6, 6.4, 10.2 |
| 10.5 | Predecir varios movimientos de golpe: la red ACT | Bloques de acciones | Supera a 10.2 con los mismos datos | 3.8, 10.2, 10.4 |
| 10.6 | Generar el movimiento quitando ruido: política de difusión | Ruido, distribuciones y tareas con varias soluciones | Resuelve una tarea con dos caminos válidos sin quedarse a medias | 2.5, 10.2, 10.5 |
| 10.7 | Empezar copiando y mejorar por experiencia propia | Unir demostraciones, correcciones y refuerzo | Supera al experto que lo enseñó en acierto o en tiempo | 5.7, 10.3 |
| 10.8 (opcional) | Dar la orden con una frase | Ajustar un modelo de visión, lenguaje y acción ya entrenado | Cumple dos órdenes distintas en la misma escena | 9.4, 10.4, 10.5 |
| 10.9 | De hacerlo bien a hacerlo con soltura: practicar hasta pulir el gesto | Medir la destreza: rapidez, suavidad, esfuerzo y constancia | Un 30 % más rápido y con menos sacudidas, sin perder acierto | 5.10, 7.3, 9.5, 10.7 |

**Técnica profesional:** aprendizaje por imitación, de los datos a la evaluación.

## Bloque IV. Fabricar

Piezas que encajan, dos manos y un trabajo completo. Aquí termina la parte de solo simulación.

### Etapa 11. Desmonta y monta

Primero se desmonta, porque es más fácil: el camino para sacar una pieza, recorrido al revés, enseña a meterla.

| Tema | Práctica (P) | Ciencia (C) | Hito | Se apoya en |
|---|---|---|---|---|
| 11.1 | Sacar un cilindro de su alojamiento | El paso estrecho entre dos piezas | 95 de cada 100 | 7.2, 8.3, 9.1 |
| 11.2 | Meterlo, con 5 mm de holgura y después con 1 mm | Tolerancias; por qué una pieza se atasca | 9 de cada 10 con 5 mm; 7 de cada 10 con 1 mm | 4.4, 10.7, 11.1 |
| 11.3 | Encajar a tientas, cuando la cámara no basta | Búsqueda guiada por fuerza; unir vista y tacto | Mejora a 11.2 con la posición mal medida a propósito | 4.3, 4.5, 7.7, 11.2 |
| 11.4 | Poner y quitar una tuerca | Par de apriete y rozamiento en la rosca | Enrosca tres vueltas, 7 de cada 10 veces | 9.3, 10.7, 11.3 |
| 11.5 | Montar y desmontar un conjunto de cuatro piezas | Grafos: decidir el orden de montaje | Lo monta entero 6 de cada 10 veces y sabe en qué paso falla | 8.5, 11.2, 11.3 |

**Técnica profesional:** montaje con contacto, guiado por fuerza y tacto.

### Etapa 12. Tiene dos manos

Menagerie incluye la mano LEAP derecha y la izquierda. Una sujeta mientras la otra trabaja.

| Tema | Práctica (P) | Ciencia (C) | Hito | Se apoya en |
|---|---|---|---|---|
| 12.1 | Dos brazos en la misma mesa sin estorbarse | Coordinación, simetría y choques entre brazos | 100 movimientos a la vez sin un choque | 8.1, 8.3 |
| 12.2 | Pasar un objeto de una mano a la otra | El instante en que las dos sujetan | 8 de cada 10 veces | 4.5, 6.2, 12.1 |
| 12.3 | Una sujeta el tarro y la otra lo destapa | Reparto de papeles y fuerzas internas | 7 de cada 10 veces | 9.3, 12.2 |
| 12.4 | Montar con dos manos el conjunto de 11.5 | Una política para las dos manos o una para cada una | Iguala o mejora el acierto o el tiempo de una sola mano | 10.5, 10.7, 11.5, 12.2 |

**Técnica profesional:** manipulación con dos brazos.

### Etapa 13. Proyecto en simulación: cilindros en tarros

Se trabaja como en un encargo real: primero el acuerdo sobre qué es «bien hecho», después el robot.

| Tema | Práctica (P) | Ciencia (C) | Hito | Se apoya en |
|---|---|---|---|---|
| 13.1 | Definir el trabajo: piezas, tarros, ritmo y fallos admitidos | De una necesidad a requisitos que se pueden medir | Hoja de requisitos cerrada antes de entrenar | 5.8, 8.5, 11.2 |
| 13.2 | Construir el puesto: dos brazos, dos manos, tacto y cámara | Presupuesto de errores: cuánto puede fallar cada parte | El puesto funciona con los programas de reglas de 8.5 | 7.5, 8.5, 12.1, 13.1 |
| 13.3 | Entrenar y comparar: reglas, imitación y refuerzo | Elegir método con datos y no por moda | Al menos un 95 % de cilindros bien metidos | 8.6, 10.5, 10.7, 12.4, 13.2 |
| 13.4 | Provocar fallos y enseñarle a recuperarse | Fiabilidad: tiempo entre fallos y modos de fallo | Trabaja una hora simulada sin ayuda | 2.5, 8.5, 13.1 |
| 13.5 | Ensayar el salto al robot real con un simulador «equivocado» | Qué cambia entre la simulación y la realidad | Mantiene el 80 % de aciertos con otra física que no ha visto | 2.3, 3.9, 6.3, 13.4 |

**Técnica profesional:** integración de un puesto robotizado en simulación.

## Bloque V. El mundo real

Se compra lo mínimo, y solo cuando toca: primero un motor, luego una mano, después un brazo. Los modelos y precios se deciden al llegar, porque cambian deprisa.

### Etapa 14. Del simulador al robot

| Tema | Práctica (P) | Ciencia (C) | Hito | Se apoya en |
|---|---|---|---|---|
| 14.1 | Dejar Colab: un ordenador propio con Linux y su terminal | Archivos, permisos y programas que funcionan igual en otro equipo | El cuaderno 3.5 funciona en tu ordenador | 0.4, 5.8 |
| 14.2 | Voltaje, corriente y potencia con una fuente y un motor | Electricidad y cómo se hablan los motores por un cable | Se predice el consumo de un motor parado y con carga | 0.3, 0.4, 2.3 |
| 14.3 | Preparar un banco de trabajo seguro antes de encender nada | Límites de fuerza y velocidad; parada de emergencia | La parada corta el movimiento en todas las pruebas | 7.3, 13.5, 14.2 |
| 14.4 | ROS 2: programas distintos que se pasan mensajes | Nodos, mensajes y relojes | La mano simulada obedece desde ROS 2 | 5.3, 14.1 |
| 14.5 | Leer y cambiar un controlador en C++ | Tiempo real: por qué un retraso puede hacer temblar al robot | Control estable a 1.000 veces por segundo en simulación | 2.2, 14.4 |
| 14.6 | Un solo motor real: mover, medir y comparar con su gemelo simulado | Ajustar el simulador a un motor de verdad | El simulado y el real se separan menos de 2 grados | 3.9, 14.2, 14.3, 14.4 |
| 14.7 | Montar la mano y repetir la etapa 3 con tu mano real | Holguras, desgaste y calor | Alcanza un punto con menos de 10 mm de error | 3.4, 3.7, 3.9, 14.3, 14.4 |
| 14.8 | Poner la cámara y el tacto reales, y calibrarlos | Sensores táctiles reales y sincronización | Cámara, tacto y motores comparten reloj, con 20 milisegundos de margen | 4.1, 4.2, 7.5, 14.4 |

**Técnica profesional:** Linux, ROS 2, C++ y puesta a punto de hardware.

### Etapa 15. Aprende en el mundo real

| Tema | Práctica (P) | Ciencia (C) | Hito | Se apoya en |
|---|---|---|---|---|
| 15.1 | Entrenar en simulación una red que gira un mando y pasarla a la mano real sin reentrenar | Transferencia directa: qué resiste y qué se rompe | Se mide la caída respecto a la simulación | 5.6, 6.3, 13.5, 14.5 |
| 15.2 | Encontrar la causa de esa caída y corregirla | Cerrar la brecha con mediciones, no a ojo | Recupera al menos la mitad de lo perdido | 3.9, 5.8, 6.4, 13.5 |
| 15.3 | Coger objetos reales con cámara y tacto | Reflejos, sombras y objetos que no estaban en el entrenamiento | 8 de cada 10 con objetos nuevos | 7.2, 7.6, 15.2 |
| 15.4 | Que el robot mejore con su propia experiencia, y tú corriges | Refuerzo con una persona en el circuito, dentro de límites seguros | Mejora clara tras unas horas de práctica real | 10.7, 14.3, 15.2 |
| 15.5 | Añadir el brazo y después el segundo | Cargas, alcance y zonas compartidas | 100 recorridos sin contacto no deseado | 8.3, 12.1, 14.3, 15.2 |
| 15.6 | Cilindros en tarros, con el robot real | Comparar lo real con los requisitos de 13.1 | 100 cilindros seguidos, con la tasa de fallos medida | 12.4, 13.1, 13.4, 15.4 |
| 15.7 | Informe de desarrollo de tu robot: qué percibe, qué sabe, qué le falta y cómo ayudarle | Diagnóstico completo de una red en el mundo real | La ayuda que propone el informe mejora el acierto más que entrenar a ciegas las mismas horas | 5.10, 6.8, 7.8, 10.9, 15.2, 15.4 |

**Técnica profesional:** pasar de simulación a realidad (sim-to-real), que piden las ofertas de este nicho.

### Etapa 16. Implantar en la industria

La red es solo una parte de lo que compra un cliente. Paga por piezas bien hechas, con seguridad y sin parones.

| Tema | Práctica (P) | Ciencia (C) | Hito | Se apoya en |
|---|---|---|---|---|
| 16.1 | Visitar un puesto manual y decidir si se puede automatizar | Estudio de viabilidad: variedad, ritmo, tolerancias | Informe de una página: sí, no o todavía no | 8.5, 13.1, 13.2 |
| 16.2 | Calcular lo que cuesta y lo que ahorra | Coste por pieza, amortización y sensibilidad | Hoja de cálculo que aguanta preguntas incómodas | 0.4, 13.4, 16.1 |
| 16.3 | Buscar los peligros del puesto y reducirlos | Evaluación de riesgos y funciones de seguridad | Tabla de riesgos revisada por un especialista | 7.3, 13.4, 14.3 |
| 16.4 | Reunir la documentación legal de un puesto | Reglamento de máquinas, marcado CE y normas ISO 10218 | Lista completa de documentos y de quién firma cada uno | 16.3 |
| 16.5 | Conectar el robot con la fábrica | Autómatas (PLC), señales y redes industriales | El robot arranca, para y avisa desde un autómata simulado | 8.5, 14.2, 14.4 |
| 16.6 | Diseñar la célula: mesa, alimentación de piezas y protecciones | Elegir herramienta: a veces una pinza gana a una mano | Diseño justificado frente a dos alternativas | 11.2, 16.1, 16.3, 16.5 |
| 16.7 | Poner en marcha y entregar | Pruebas de aceptación en taller y en casa del cliente | Protocolo de pruebas que se aprueba o se suspende | 13.1, 16.4, 16.6 |
| 16.8 | Mantenerlo: vigilar, detectar que empeora y reentrenar | Cambiar una red en producción sin riesgo y poder volver atrás | Una versión peor se detecta y se retira en un ensayo | 5.8, 15.4, 16.7 |
| 16.9 | Escribir una propuesta para un cliente | Alcance, plazos, garantía y qué no se promete | Propuesta completa para un caso real | 16.2, 16.4, 16.8 |
| 16.10 | Primer piloto con un cliente | Gestionar un proyecto con incertidumbre | Piloto entregado según el protocolo de 16.7 | 16.7, 16.9 |

**Técnica profesional:** la del integrador de robots, de la visita al mantenimiento.

## Mapa de la ciencia

Ninguna materia se da por sabida. Cada una se repasa desde cero cuando la mano la necesita y vuelve más adelante con más profundidad.

| Materia | Empieza en | Vuelve en |
|---|---|---|
| Aritmética, ecuaciones y porcentajes | 0.2 a 0.4 | en todas las etapas |
| Funciones y gráficas | 0.5 | 3.2, 3.3 |
| Derivadas e integrales | 1.1 y 1.2 | 3.3, 3.4, 3.7, 7.1, 7.3 |
| Ángulos, seno y coseno | 1.4 | 2.1, 2.4, 3.6, 4.4 |
| Vectores y matrices | 3.6 | 4.1, 6.1, 6.6, 7.1, 10.4 |
| Probabilidad y estadística | 2.5 | 3.1, 4.2, 5.1, 5.8, 10.6, 13.4 |
| Movimiento, control y dinámica | 1.5 y 2.2 | 4.5, 7.1, 8.2 a 8.4, 14.5 |
| Fuerzas, contacto y fricción | 1.3 | 4.1, 4.4, 6.1, 6.2, 11.2 |
| Energía y mecanismos | 7.3 | 9.1 a 9.3, 14.3, 16.3 |
| Visión: imagen y cámara | 0.1 | 0.2, 0.3, 0.5, 2.4, 2.5, 3.1, 3.8, 4.6, 7.5, 7.6, 10, 14.8 |
| Redes neuronales | 3.2 a 3.5 | 3.8, 6.4, 10.4, 10.6 |
| Aprendizaje por refuerzo | 5.1 a 5.7 | 6.3, 6.6, 8.6, 10.7, 15.4 |
| Aprendizaje por imitación | 10.1 y 10.2 | 10.3 a 10.7, 12.4, 13.3 |
| Electricidad y motores | 2.3 | 14.2, 14.6 |
| Programación e ingeniería de software | 0.2 a 0.5 | 5.3, 5.8, 14.1, 14.4, 14.5, 16.8 |
| Fiabilidad, seguridad y negocio | 5.8 | 13.1, 13.4, 14.3, 16.1 a 16.10 |
| Qué ocurre dentro de la red al aprender | 3.10 y 3.11 | 4.6, 5.10, 5.11, 6.8, 7.8, 9.4, 9.5, 10.9, 15.7 |

## Por qué este orden

El orden sale de dos sitios: cómo se desarrolla un bebé y lo que he medido con la mano LEAP en el simulador.

Un bebé se mira las manos y alarga el brazo sin acertar a los 3 meses. Agarra con toda la palma a los 5, alcanza y coge a los 6, y hace la pinza a los 8 ([Law y otros, 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC3902213)). El curso cambia una cosa: la vista va antes que el tacto. En el robot infantil simulado [Baby Sophia](https://arxiv.org/pdf/2511.09727) fue al revés. Aquí la cámara va primero porque es lo más fácil de añadir y de entender.

Estas pruebas rápidas, del 24 de diciembre de 2026, fijan varias decisiones. No son todavía los cuadernos del curso.

| Prueba con la mano LEAP | Resultado | Qué decide |
|---|---|---|
| Distinguir su mano de otra que se mueve por su cuenta, con 40 movimientos | Acierta 12 de 12 | Reconocerse (3.1) puede ir antes que cualquier red neuronal |
| Llevar una yema a un punto con lo aprendido de 100 y de 500 balbuceos | 3,1 mm y 1,8 mm de error medio | La primera red (3.5) se entrena en segundos |
| Localizar una yema en la imagen con una red sencilla | 12 mm con un dedo; entre 35 y 53 mm con la mano entera | Verse entera (3.8) necesita una red convolucional |
| Mandar posturas al azar, sin aprender | Girar un mando 30 grados: 53 %. Pulsar un botón: 49 %. Tocar otra yema con el pulgar: 22 %. Empujar un cubo 3 cm: 15 %. Sujetarlo boca abajo: 4 % | Primero mover cosas (etapa 5), después sujetarlas (etapa 6) |
| Aprender a sujetar el cubo por prueba y error, con 1.600 intentos | Pasa del 4 % a entre el 91 y el 97 %, en unos 23 segundos | La etapa 6 empieza sin red neuronal ni GPU |
| Coger un cilindro de la mesa con agarres al azar | 20 mm: 2 %. 30 mm: 7 %. 50 mm: 14 %. 70 mm: 6 % | Se empieza por 50 mm; 20 mm queda fuera por ahora |
| Dejar caer un cilindro de 30 mm en un tarro, sin mano | Entra incluso con 0,5 mm de holgura por lado | El simulador sirve para encajar; falta probarlo con la mano |
| Abrir una red que solo aprendió a predecir la yema y buscar en ella la articulación anterior | Aparece con 3,6 mm de error. En una red sin entrenar, 19,7 mm | Mirar dentro de la red (3.10) funciona desde la primera que se entrena. Al preparar 3.10 salió 1,2 mm en la red entrenada, 6,0 sin entrenar y 4,9 leyendo solo las órdenes: 5 mm por sí solos no prueban nada |

El porcentaje de coger de la mesa no se compara con los demás: ahí el azar elegía entre agarres ya colocados junto al objeto.

Abrir las redes también es útil en la práctica. Un estudio con robots movió el objeto 10 a 15 cm y repitió dentro de la red la actividad grabada antes: el brazo fue al sitio antiguo en 50 de 50 intentos ([Grant y otros, 2026](https://arxiv.org/html/2603.19233)). La red había aprendido lugares, no objetos, y el porcentaje de acierto por sí solo no lo muestra. Imaginar antes de actuar (5.11) también tiene precedente: un robot de cuatro patas aprendió a andar en una hora de práctica real ([DayDreamer](https://arxiv.org/abs/2206.14176)).

## Qué cabe en Colab

Las etapas 0 a 5 están pensadas para Colab gratuito, sin tarjeta gráfica (GPU). Las etapas 6 y 7 y el tema 8.1 también se han podido hacer sin ella. Más adelante, varios entrenamientos la necesitarán. La etapa 14 pide ya un ordenador propio.

| Etapas | Qué piden | Qué se sabe |
|---|---|---|
| 0 a 4 | Procesador normal | Un solo núcleo simula unos 40.000 pasos por segundo con la mano. Es mi medida, no la de Colab |
| 5.1 a 6.4 | Procesador normal | Comprobado solo en 6.1, con búsqueda por prueba y error. Falta medir cuánto tardan las redes, desde 5.5 |
| 6.5 a 6.7 | Procesador, con todos sus núcleos | Con el método de la nube, unas 220 manos simuladas a la vez que el reloj en los cuatro núcleos de la Raspberry. Con redes grandes haría falta una GPU: reorientar un cubo con la mano LEAP costó unos 35 minutos en una RTX 4090 ([MuJoCo Playground](https://arxiv.org/html/2502.08844v1)) |
| 7 a 9 | Procesador; GPU para las redes con cámara | Dos brazos con dos manos: 24.000 pasos por segundo, sin tocar objetos |
| 10 | GPU | ACT pide de 2 a 6 GB de memoria gráfica; la difusión, de 8 a 14; un modelo pequeño con lenguaje, de 10 a 16 ([guía de LeRobot](https://huggingface.co/docs/lerobot/main/hardware_guide.md)) |
| 11 a 13 | GPU, quizá de pago | Es la parte simulada con más incertidumbre |
| 14 a 16 | Ordenador propio con Linux y hardware real | Aprender en el robot real con correcciones humanas se ha hecho con una sola RTX 4090 ([HIL-SERL](https://arxiv.org/html/2410.21845)) |

Tres límites condicionan los cuadernos:

- **Colab gratuito no garantiza nada.** Las sesiones duran como mucho 12 horas, se cortan si no hay actividad y la GPU disponible cambia ([preguntas frecuentes de Colab](https://research.google.com/colaboratory/faq.html)). Por eso todo entrenamiento largo guardará su progreso y podrá reanudarse.
- **Dibujar la mano es lento sin GPU.** Con las piezas detalladas salieron 9 imágenes pequeñas por segundo; con la forma simplificada, 144. Las prácticas con cámara usarán la simplificada.
- **Los cilindros complican la GPU.** Una de las versiones de MuJoCo para GPU, MJX-JAX, no calcula choques de cilindros con cajas ni mallas ([documentación](https://mujoco.readthedocs.io/en/stable/mjx.html)). Usaremos la otra, MuJoCo Warp, que pide GPU de NVIDIA.

## Qué es seguro y qué es suposición

- **El orden sin saltos está comprobado, con un límite.** Un programa ha revisado los 118 temas y ninguno usa una idea sin enseñar. La lista de ideas que necesita cada tema la he hecho yo, así que puede faltar alguna. Si aparece un hueco al preparar un cuaderno, se añade el tema.
- **Los hitos son una propuesta.** Están apoyados en pruebas propias los de las etapas 0 a 5, y el de 6.1. Los demás se ajustarán al preparar cada cuaderno, y el cambio se anotará aquí.
- **La duración es una estimación mía, sin datos detrás.** Con 6 a 10 horas por tema, la parte simulada pide entre 560 y 930 horas: de 13 a 21 meses a 10 horas por semana. La parte real suma al menos 150 a 250 horas, más compras y averías.
- **El curso cubre el conocimiento, no sustituye un título.** Algunos clientes o trámites pueden pedir un técnico titulado. Ser experto exige además muchas horas con robots reales y varios proyectos entregados, que ningún cuaderno da.
- **La mano LEAP sirve para aprender, no para vender tal cual.** El programa que la mueve tiene licencia MIT, pero los planos son CC BY-NC-SA, que no permite uso comercial ([repositorio de LEAP Hand](https://raw.githubusercontent.com/leap-hand/LEAP_Hand_API/main/readme.md)). Para un cliente hará falta permiso de sus autores u otra mano. Los métodos se conservan; las redes habrá que reentrenarlas.
- **Quien integra un robot asume obligaciones legales.** El Reglamento (UE) 2023/1230 de máquinas se aplica desde el 20 de enero de 2027. Quien modifica de forma sustancial una máquina pasa a tener las obligaciones del fabricante ([resumen de TÜV SÜD](https://www.tuvsud.com/es-es/centro-recursos/articulos-de-opinion/explicacion-nueva-regulacion-maquinas)). La norma ISO 10218 de robots industriales se renovó en 2025 y su parte 2 se dirige a los integradores ([resumen](https://www.mmh.com/article/iso-updates-industrial-robot-safety-standards-2025/Robotics)). En un caso real hará falta un especialista.
- **Aprender en el robot real es posible, pero no está probado aquí.** Un trabajo llegó a casi el 100 % de acierto en la mayoría de sus tareas con 1 a 2,5 horas de práctica real, partiendo de demostraciones y correcciones humanas ([HIL-SERL](https://arxiv.org/html/2410.21845)). No era con la mano LEAP.
- **La etapa 11 es la más arriesgada de la simulación.** Un trabajo reciente de montaje con mano robótica necesitó 7 días de entrenamiento previo en una GPU profesional, más un día por tarea ([Play2Perfect](https://arxiv.org/pdf/2606.26428)). Haremos una versión reducida: más holgura, menos piezas y demostraciones sacadas de desmontar, como en [AutoMate](https://arxiv.org/html/2407.08028v2).
- **Las roscas se simplifican.** La rosca será una articulación que avanza al girar, sin dientes. Lo he probado: 2,99 mm por vuelta cuando se pedían 3. Otros investigadores también la simplifican ([Hsieh y otros, 2025](https://arxiv.org/html/2512.02011v1)).
- **El agua no se simula como líquido.** En 7.4 se sustituye por un contenido que se mueve dentro del vaso, y el cuaderno C explica qué se pierde.
- **El tacto simulado es simple.** Cada yema mide cuánta presión recibe (y en 4.4, también cuánto la empujan de lado), no la forma de lo que toca. La mano LEAP original tampoco lleva sensores de tacto ([artículo original](https://ar5iv.arxiv.org/html/2309.06440)): en 14.8 habrá que elegirlos y añadirlos.
- **El contenido se ha contrastado con pocas ofertas de empleo.** Tres de aprendizaje de robots piden refuerzo, imitación, simulación y experiencia con robots reales ([Apptronik](https://jobs.b.capital/companies/apptronik/jobs/88962139-software-engineer-dexterous-manipulation), [Under Control Robotics](https://job-boards.greenhouse.io/undercontrolroboticsinc/jobs/4286827009), [Dexmate](https://www.builtinsf.com/job/robot-learning-engineer/7986915)). Una de integración pide Linux, C++, redes industriales y normas de seguridad ([NEURA Robotics](https://jobs.neura-robotics.com/offer/robotics-control-system-integration/3875aa17-1c90-44cd-88fe-40270df134ad)).

## Palabras que aparecen en este índice

| Palabra | Qué significa |
|---|---|
| ACT | Red que aprende de demostraciones y predice varios movimientos seguidos, no uno a uno |
| Aprendizaje por refuerzo | Aprender probando: cada intento recibe una nota y se repite lo que puntúa mejor |
| Balbuceo motor | Moverse al azar para descubrir qué hace cada orden, como un bebé que agita los brazos |
| Cinemática directa | Calcular dónde acaba la yema si conoces los ángulos de los dedos |
| Cinemática inversa | Lo contrario: qué ángulos hacen falta para que la yema llegue a un punto |
| Cono de fricción | El límite de empuje lateral antes de resbalar, como un zapato en una rampa |
| Control PD | Mover un motor como si un muelle tirase de él hacia la meta y un amortiguador lo frenase |
| Cuaternión | Cuatro números que describen hacia dónde está girado un objeto |
| Descenso de gradiente | Mejorar a pasitos cuesta abajo, siguiendo la pendiente del error |
| GPU | Tarjeta gráfica: hace miles de cuentas sencillas a la vez |
| Holgura | El espacio libre entre dos piezas que encajan |
| Impedancia | Lo blanda o dura que se muestra la mano cuando algo la empuja |
| Jacobiano | Tabla que dice cuánto se mueve la yema si giras un poco cada articulación |
| MuJoCo | El simulador de física donde vive la mano |
| Par | Fuerza de giro, como la que haces con una llave inglesa |
| Política | La regla que decide qué hacer según lo que se percibe; en el curso suele ser una red |
| PPO | Método de refuerzo muy usado, que mejora la política con cambios pequeños y seguros |
| Red convolucional | Red neuronal para imágenes, que busca bordes y formas por zonas |
| Red neuronal | Una función con miles de números ajustables que aprende de ejemplos |
| Sobreajuste | Memorizar los ejemplos en lugar de aprender la regla |

| Más palabras, de las etapas nuevas | Qué significa |
|---|---|
| Aleatorización de dominio | Cambiar a propósito pesos, roces y luces al entrenar, para que la red no se confíe |
| Autómata (PLC) | El ordenador robusto que coordina las máquinas de una fábrica |
| Calibración mano-ojo | Averiguar dónde está la cámara respecto a la mano, para que coincidan lo que ve y lo que toca |
| DAgger | Aprender de correcciones hechas justo donde el robot falla |
| Filtro de Kalman | Mezclar lo que esperas con lo que mides, según cuánto te fíes de cada cosa |
| Git | Un historial de versiones del trabajo, para poder volver atrás |
| Marcado CE | La declaración de que una máquina cumple las normas europeas |
| Política residual | Red que solo aprende a corregir lo que hace mal un programa de reglas |
| PyTorch | La herramienta con la que se construyen y entrenan las redes |
| ROS 2 | Sistema para que las partes de un robot se pasen mensajes |
| SAC | Método de refuerzo que aprovecha también los intentos antiguos |
| Sim-to-real | Llevar al robot real lo aprendido en el simulador |
| Lesión | Apagar una parte de la red, o un sentido, para ver qué deja de saber hacer |
| Modelo del mundo | Red que predice qué pasará si el robot hace algo; le permite ensayar sin moverse |
| Representación interna | El resumen en números que la red se hace de lo que percibe |
| Sonda | Prueba sencilla que comprueba si cierta información está guardada dentro de la red |

## Cómo se mantiene

Este documento es la referencia única del curso. Al entregar un tema se añade el enlace a sus cuadernos y se corrige el hito si la prueba real lo pide. El estado de una etapa cambia al superar todos sus hitos obligatorios. Los temas nuevos se añaden al final de su etapa, para no mover los números.

## Registro de cambios

| Fecha | Qué cambió | Por qué |
|---|---|---|
| 24-12-2026 | Nueva sección «El eje del curso: la mano que se ve a sí misma». Los temas 0.1 a 0.5 incluyen la cámara; la visión empieza en 0.1 en el mapa de la ciencia; 2.4 pasa a montar el ojo dentro del modelo, porque la cámara ya existe desde 0.1. Sección fija «Lo que ve la mano» en todo cuaderno P | gregori fijó que la relación cámara-mano, y cómo la mano aprende de sí misma viéndose, es el eje central del curso |
| 24-12-2026 | Las yemas llevan pegatinas de color (índice rojo, corazón verde, anular magenta, pulgar amarillo) en lugar de naranja todas | Con colores distintos la cámara distingue cada dedo: el centro de cada yema visible sale a menos de 1 píxel del verdadero |
| 24-12-2026 | Hito 0.2 ampliado: además de adoptar las tres posturas, la mano las reconoce en fotos con los motores cambiados hasta 5 grados | Probado: 30 de 30 aciertos con tres juegos de posturas distintos |
| 24-12-2026 | El índice pasa a una página propia, generada desde `docs/INDICE_MAESTRO.md`; la tabla del recorrido marca la etapa 0 en curso | El documento original no se puede editar desde la Raspberry |
| 24-12-2026 | Nuevo cuaderno Py0.1, «Python desde cero», en paralelo a P0.1 | gregori vio que el código de P0.1 intimida sin saber Python, y pidió empezar fuerte con Python desde el primer momento |
| 26-12-2026 | P0.1 termina con la mano aprendiendo: practica 20 veces, saca una regla y acierta filas nuevas de su foto a una fila como mucho | Es el propósito del curso, y tiene que verse el primer día, sin saber programar |
| 26-12-2026 | Py0.1, de unas 15 horas, se reparte en seis cuadernos: Py0.1 a Py0.4, Py0.5a y Py0.5b. El recorrido de un tema pasa a ser P, Py y C | Cada pieza de Python llega justo después de usarla. Antes, P0.1 mandaba a un cuaderno larguísimo a mitad del primer día |
| 26-12-2026 | Ejercicios «✏ Tu turno» y repasos «¿Te acuerdas?» en los cuadernos. Los hitos 0.2 y 0.3 piden una parte escrita por el alumno | Los hitos se superaban solo con pulsar ▶. gregori aprobó los ejercicios y dejó la organización del curso en manos de Claude |
| 26-12-2026 | Hechos P0.4, C0.4, P0.5 y C0.5. En 0.4 y 0.5 el orden es Py, P y C. El hito 0.4 prueba los arreglos con posturas nuevas y añade el diario; el 0.5 añade que el retrato prediga órdenes no probadas | P0.4 necesita saber leer errores, y P0.5, NumPy. Un hito tiene que medirse con casos que no se han visto |
| 26-12-2026 | Hecha la etapa 1, con P y C en cada tema y sin cuadernos Py. Los cinco hitos añaden una parte en la que la mano aprende mirando: medir una velocidad, la gravedad de un planeta, el peso de un cubo, el sitio de su nudillo y su propio freno. 1.3 se apoya también en 1.2; 1.4, en 0.5; y 1.5, en 1.4 | La cámara es el eje del curso, y los hitos de esta etapa no la mencionaban. Todos están probados con casos al azar, y suspenden con respuestas malas |
| 26-12-2026 | Hecha la etapa 2, con P y C en cada tema. Los cinco hitos añaden una parte en la que la mano usa su ojo. 2.3 se apoya también en 1.5, y 2.4, en 2.1. Desde 2.4, el ojo va atornillado a la palma y ve la mano en primera persona. P2.5 estrena «La mente del robot» | La cámara es el eje del curso. El ojo en la palma se moverá con la mano cuando haya un brazo. Probado con casos al azar, y los hitos suspenden con respuestas malas |
| 26-12-2026 | Hecha la etapa 3, con P y C en cada uno de sus once temas y «La mente del robot» en cada P. Hitos ampliados: 3.1 incluye «ninguna es la mía»; 3.7, llegar a un píxel solo mirándose; 3.8, aguantar con menos luz; 3.9, cuatro operaciones y una falsa; 3.10, el doble de bien que el mejor control; 3.11, un médico automático. 3.6 se apoya también en 2.4; 3.7, en 2.3 y 2.4; 3.8, en 3.6; 3.9, en 3.1; y 3.11, en 3.4 | El hito de 3.10 se podía aprobar con trampa: leyendo las cuatro órdenes, sin red, ya se acierta con 4,9 mm, y con una red ancha sin entrenar, con 1,4. En 3.8, una red normal acierta igual que una convolucional si el ojo y el fondo no cambian: C3.8 enseña dónde está la diferencia de verdad. Todos los hitos suspenden con respuestas malas |
| 26-12-2026 | Hecha la etapa 4, con P y C en cada tema. Hitos ampliados: 4.1, el sitio del peso con los ojos cerrados y otra piel; 4.2, a la cuarta parte del ruido en vez de la mitad; 4.3, tras un golpe secreto en el pulgar y casi a oscuras; 4.4, sujetar apretando lo justo; 4.5, contra tres cosas que se mueven; 4.6, acertar por separado cuando toca y cuando no. «Se apoya en» puesto al día | El tacto se cuenta siempre junto a la vista: cada P compara qué sabe el ojo, qué sabe la piel y qué solo saben los dos juntos. En 4.6, decir siempre «no toca» acertaría en 84 de cada 100 yemas, así que un porcentaje suelto no prueba nada |
| 27-12-2026 | Hecha la etapa 5, con P y C en cada uno de sus once temas. Hitos precisados: 5.1, tres timbres nuevos; 5.2 y 5.6, dos manos y no una; 5.5, superar a la mejor mano que no mira; 5.7, la sexta parte de intentos; 5.8, repetirlo desde una copia; 5.9, la peor curiosa contra el mejor azar; 5.10, un médico que acierta con pacientes que no conoce; 5.11, saber además cuándo no fiarse | Una sola mano puede tener suerte: con las mismas piezas y otra semilla, una acierta 13 veces y otra 183. Medido por el camino: la curiosidad rescata a las manos que se rinden, pero solo si se va apagando (170 aciertos de 200, frente a 127 sin ella y 137 si es fija), y al ensayar en la cabeza casi todo el beneficio viene de cambiar la meta de los recuerdos, no de imaginar acciones |
| 27-12-2026 | Etapas 6 y 7 a medias. Hechos todos los temas menos P6.5, P6.6, P6.7 y P7.7. Precisados los hitos de 6.2 y 6.4 | En 6.4, saber el peso apenas ayuda a elegir cuánto apretar; donde la memoria sí se nota es al buscar cajas vacías. Los hitos de la etapa 7 están sin repasar en este índice, y falta probarlos con respuestas malas |
| 28-12-2026 | Hechos P6.5, P6.7, P7.7 y los temas 8.1 y 8.2; completa la etapa 7. Precisados los hitos de 6.5, 6.7, 8.1, 8.2 y toda la etapa 7. P6.5 y P6.7 se hacen en el procesador, sin tarjeta gráfica | En 6.5, mil manos no aprenden más que 64 si el examen es fácil, porque empatan. En 6.7, afinar 113 números a la vez empeoraba, y tres mandos bastan. En 7.7, la maestra pedía más precisión de la que la alumna puede ver |
| 28-12-2026 | Hechos los temas 8.3 y 8.4. Precisados sus hitos: en 8.3, la mano ve las cajas con su ojo y se acuerda de los caminos; en 8.4 averigua lo que pesa su cuerpo y lo que lleva | En 8.3, los viajes que no salían nunca no eran por las cajas: la mano tenía que atravesar su propio antebrazo. En 8.4, quieta se cae 3 cm, pero en marcha va casi 40 cm tarde: hacía falta mirar el camino entero, no solo la llegada |
| 28-12-2026 | Hechos los temas 8.5, 8.6 y 9.1; completa la etapa 8. Precisados sus hitos. En 9.1, el cajón sale hacia un lado que no se ve desde fuera, para que haya que notarlo con la muñeca | En 8.5, un fallo de cada mil piezas tenía un motivo: los dedos rozaban la zona al volver. En 8.6, imitar los mejores intentos propios es más fiable que buscar los pesos con la nube. En 9.1, si el cajón saliera siempre recto no haría falta sentir nada |
| 28-12-2026 | Hecho el tema 9.2, y precisado su hito: 50 grados, 30 newtons y acertar el lado de la bisagra | Pasados los 55 grados la fuerza se dispara. La bisagra y el giro de la manilla no se ven desde fuera: la mano los deduce de por dónde la deja ir la puerta |
| 28-12-2026 | Hecho el tema 9.3, y precisado su hito: también dejarla de pie, apretarla, no pasar de 50 newtons y decir cuántas vueltas tiene la rosca | La mano no nota si la tapa gira o si le resbalan los dedos: lo cuenta con el ojo, por dos pegatinas. Y aprende algo de su propio cuerpo: cuánto se le corre lo que coge |
| 28-12-2026 | Hecho el tema 9.4, y precisado su hito: también cerrar, repasar sin olvidar y abrir con la mano | La red practica en un mundo imaginado muy sencillo, y el maestro es el propio mecanismo. Después funciona en la mano simulada, que no había visto |
| 28-12-2026 | Entregado P6.6, el que faltaba de la etapa 6 | Se quedaba atascado porque la nube de pruebas se cerraba demasiado pronto. Volver a abrirla dos veces lo arregla |
| 28-12-2026 | Hecho el tema 9.5 y completa la etapa 9. Precisado su hito: también con la mano, sin golpes y sin olvidar | Lo que más se gana no son intentos. Practicando con la mano, la que empieza de cero da golpes de miles de newtons, y la que ya sabe, ninguno |
| 28-12-2026 | Rehecho el arco de P9.2, y más exigente su hito: 60 grados en vez de 50, y decir cuánto se ha abierto la puerta | Una respuesta mala superaba el hito. La mano sumaba órdenes en vez de contar desde donde estaba de verdad, y torcer la flecha no servía de nada. Ahora sirve: 53 puertas de 56, contra 43 |
| 28-12-2026 | Hecho el tema 10.1, y precisado su hito: demostraciones con el ratón, que se repiten clavadas, y un examen con piezas nuevas | La mano se lleva con cuatro números, diez veces por segundo, y eso cabe en un dibujo dentro del cuaderno. Al medir quién enseña mejor, persona o programa, salió que da igual: lo que cuenta es dónde estaba la pieza |
| 28-12-2026 | Hecho el tema 10.2, y precisado su hito: la caída se mide con tres redes de distinta semilla, y su intervalo no puede tocar el cero | Con las mismas demostraciones, una red coge 12 de 12 piezas y otra, 4: con una sola se cree uno lo que le toque. Al medir salió también un truco de una línea (que los números tiemblen al estudiar) que arregla casi todo. Está en C10.2, con sus límites, y 10.3 tendrá que ganarle a él y no solo a la copia sencilla |
| 30-12-2026 | Hecho el tema 10.3, y precisado su hito: los mismos apuntes de maestro para los dos bandos, dos redes por bando y un intervalo que no toca el cero | Con 1800 apuntes, recitar acaba 0 de 24 y preguntar, 24 de 24. El temblor de 10.2 casi empata en su sitio si estudia casi el doble (34 de 36), pero no cuando la mano empieza lejos (23 contra 34). C10.3 añade la factura: qué método sale mejor depende de cuántos robots cuida cada persona |
