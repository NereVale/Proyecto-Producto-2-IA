EL RETO BUSCADOR

El Reto del Buscador es un minijuego educativo desarrollado en Python con interfaz gráfica en Tkinter, diseñado para evaluar y reforzar conocimientos sobre algoritmos de búsqueda en Inteligencia Artificial. El juego integra un modelo de procesamiento de lenguaje natural entrenado en Machine Learning for Kids para analizar y clasificar las respuestas abiertas de los jugadores en tiempo real.


¿CÓMO FUNCIONA EL JUEGO?

El jugador debe elegir entre 3 categorías principales de algoritmos de búsqueda, cada una dividida en 3 niveles de dificultad progresiva:

-Búsqueda no informada (algoritmo_ciego)

-Búsqueda informada (algotirmo_informado)

-Búsqueda metaheurística (algoritmo_evolutivo)


MECÁNICA Y REGLAS: 

-Cada nivel consta de 3 preguntas situacionales o conceptuales.

-El jugador debe describir el escenario o comportamiento con sus propias palabras, sin mencionar explícitamente el nombre del algoritmo.

-El sistema limpia el texto ingresado y lo envía al modelo de Machine Learning, el cual determina a qué categoría pertenece la descripción y su porcentaje de confianza.

-Cada respuesta correcta suma puntos (33, 33 y 34 puntos respectivamente, para un total de 100).

-Para desbloquear el siguiente nivel de una categoría, es necesario superar el umbral de 70 puntos.


ESTRUCTURA DEL PROYECTO 

El repositorio está compuesto por tres módulos principales en Python:

" app_reto_buscador.py ": Archivo principal que contiene toda la interfaz gráfica (menú, pantalla de preguntas, pantalla de resultados), la lógica de puntuación, el manejo de hilos (threading) para evitar que la ventana se congele durante las consultas a internet y la limpieza de texto mediante expresiones regulares.

" modelo_AB.py ": Módulo encargado de la comunicación con la API REST de Machine Learning for Kids mediante peticiones HTTP (GET), enviando el texto del usuario y devolviendo las etiquetas con sus respectivos porcentajes de confianza. (También puede ejecutarse de forma independiente en consola para realizar pruebas rápidas).

" preguntas.py ": Banco de datos estructurado en diccionarios que almacena las preguntas correspondientes a cada categoría y nivel de dificultad.


REQUISITOS PREVIOS

-Python 3.8 o superior.

-Conexión a internet activa (necesaria para consultar el modelo alojado en Machine Learning for Kids).

-Librería externa requests para realizar las peticiones HTTP. (Tkinter, re y threading vienen incluidos por defecto en Python).


INSTALACIÓN Y EJECUCIÓN

1. Clona o descarga este repositorio en tu computadora asegurándote de que los tres archivos (app_reto_buscador.py, modelo_AB.py y preguntas.py) estén en la misma carpeta.

2. Instala la dependencia necesaria abriendo una terminal o símbolo del sistema y ejecutando:( pip install requests )

3. Ejecuta la aplicación principal: ( python app_reto_buscador.py )
   
NOTA SOBRE LA API KEY

El archivo modelo_AB.py ya incluye una clave de acceso (key) que ya no sirve porque solo tiene un tiempo de usos de dos hora. Solo genera otra clave de acceso atraves del modelo proporcionado o si deseas utilizar tu propio modelo entrenado, simplemente reemplaza el valor de la variable key dentro de modelo_AB.py por la clave de tu proyecto.

Desarrollado por NereVale
