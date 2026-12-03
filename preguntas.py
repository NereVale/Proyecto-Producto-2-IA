"""Preguntas de "El reto del buscador": 3 por nivel, 3 niveles por categoría.

La clave de cada categoría es la etiqueta exacta con la que se entrenó el
modelo en Machine Learning for Kids.
"""

PREGUNTAS = {
    "algoritmo_ciego": {
        1: [
            "Describe una situación cotidiana donde tengas que buscar algo de forma totalmente sistemática sin saber qué tan lejos está la salida o el objeto.",
            "Explica cómo resolverías un laberinto sencillo probando cada uno de los caminos posibles paso a paso.",
            "Menciona un ejemplo de cómo buscarías un archivo específico dentro de las carpetas de tu computadora explorando cada directorio.",
        ],
        2: [
            "Describe cómo opera un proceso que revisa primero todos los niveles más cercanos al punto de partida antes de avanzar más hondo.",
            "Explica el comportamiento de un sistema que avanza profundamente por una sola rama de un árbol de decisiones hasta agotarla antes de retroceder.",
            "Describe un escenario en un grafo donde no se cuenta con información de distancias y se requiere recorrer los nodos siguiendo reglas predefinidas.",
        ],
        3: [
            "Detalla el funcionamiento técnico de un método de exploración que utiliza una estructura de tipo pila (LIFO) para profundizar de manera estricta en una rama.",
            "Explica un caso de resolución de un rompecabezas generando estados sucesores de manera sistemática mediante una cola FIFO hasta dar con la condición final.",
            "Describe las características de un proceso de búsqueda que explora un gran volumen de estados sin utilizar ninguna estimación heurística o de distancia hacia la meta.",
        ],
    },
    "algotirmo_informado": {
        1: [
            "Describe cómo utilizas un sistema de mapas o GPS en tu teléfono para encontrar la mejor ruta hacia un destino desconocido.",
            "Explica cómo un personaje de un videojuego decide moverse por el mapa esquivando obstáculos para alcanzar a un objetivo.",
            "Menciona un ejemplo de cómo un robot calcula la distancia que le falta para llegar a su estación de carga.",
        ],
        2: [
            "Describe una situación donde se evalúan las piezas que están fuera de su posición correcta para resolver un rompecabezas.",
            "Explica cómo funciona un método que prioriza siempre el nodo o camino que parece estar más cerca de la meta según una función heurística.",
            "Describe un escenario donde se comparan distancias y tiempos estimados para orientar la elección eficiente de un trayecto.",
        ],
        3: [
            "Detalla cómo opera un algoritmo que combina de manera simultánea el costo acumulado de un recorrido con una estimación matemática del costo restante.",
            "Explica el papel de una función de evaluación h(n) al calcular una aproximación numérica para orientar la búsqueda hacia el objetivo.",
            "Describe cómo un planificador utiliza estimaciones de costos futuros para reducir drásticamente la cantidad de estados explorados en comparación con métodos ciegos.",
        ],
    },
    "algoritmo_evolutivo": {
        1: [
            "Describe un problema en el que necesites organizar los horarios de clases de una escuela optimizando materias, salones y disponibilidad docente.",
            "Explica cómo plantearías un problema para distribuir tareas entre distintas máquinas con el fin de reducir el tiempo total de producción.",
            "Menciona un ejemplo de cómo diseñar una ruta de reparto optimizando la distancia total al visitar numerosos destinos.",
        ],
        2: [
            "Describe un proceso donde se crea una población inicial de soluciones candidatas y se evalúa la calidad de cada una mediante una función de aptitud.",
            "Explica qué significa que los individuos con mayor aptitud tengan más posibilidades de reproducirse en un sistema de optimización.",
            "Describe cómo se combinan las características o genes de dos soluciones candidatas mediante cruza para generar descendencia nueva.",
        ],
        3: [
            "Detalla cómo la introducción aleatoria de mutaciones en los genes permite a un sistema explorar nuevas alternativas y evitar estancamientos locales.",
            "Explica cómo opera un optimizador evolutivo que repite procesos de selección, cruza y modificación sucesiva a lo largo de múltiples generaciones hasta alcanzar una solución óptima.",
            "Describe un escenario donde un sistema conserva a los mejores individuos de rendimiento y descarta a los demás para maximizar una función de aptitud en la siguiente generación.",
        ],
    },
}
