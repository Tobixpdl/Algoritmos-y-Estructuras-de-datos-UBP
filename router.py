import heapq
from collections import deque


class Vertice:
    """
    Representa un vértice dentro de un grafo de rutas.

    Cada vértice tiene un identificador y un diccionario de vecinos, donde se
    guarda el peso o distancia hacia cada conexión.
    """

    def __init__(self, id):
        """
        Inicializa un vértice sin vecinos.

        Parámetros:
        id: identificador o nombre del vértice.
        """
        self.id = id
        self.vecinos = {}

    def agregar_vecino(self, vecino, peso=1):
        """
        Agrega o actualiza una conexión hacia otro vértice.

        Parámetros:
        vecino: identificador del vértice vecino.
        peso: costo, distancia o peso de la conexión.
        """
        self.vecinos[vecino] = peso

    def obtener_vecinos(self):
        """
        Devuelve los vecinos conectados con el vértice.

        Retorna:
        Una lista con los identificadores de los vecinos.
        """
        return list(self.vecinos.keys())

    def obtener_peso(self, vecino):
        """
        Obtiene el peso de la conexión hacia un vecino.

        Parámetros:
        vecino: identificador del vértice vecino.

        Retorna:
        El peso de la conexión, o None si el vecino no existe.
        """
        return self.vecinos.get(vecino, None)


class Router:
    """
    Modela un grafo de rutas entre ciudades o puntos del sistema.

    Permite agregar vértices y aristas, consultar vecinos, mostrar rutas,
    obtener rutas por ciudad y calcular caminos mínimos con el algoritmo de Dijkstra.
    """

    def __init__(self, dirigido=False):
        """
        Inicializa un grafo vacío.

        Parámetros:
        dirigido: indica si las aristas del grafo tienen una sola dirección.
        """
        self.vertices = {}
        self.dirigido = dirigido

    def agregar_vertice(self, id):
        """
        Agrega un nuevo vértice al grafo si todavía no existe.

        Parámetros:
        id: identificador del vértice que se desea agregar.

        Retorna:
        True si el vértice fue agregado, o False si ya existía.
        """
        if id not in self.vertices:
            self.vertices[id] = Vertice(id)
            return True
        return False

    def agregar_arista(self, origen, destino, peso=1):
        """
        Agrega una conexión entre dos vértices del grafo.

        Si alguno de los vértices no existe, se crea automáticamente. En grafos
        no dirigidos, también se agrega la conexión inversa.

        Parámetros:
        origen: vértice desde donde sale la arista.
        destino: vértice al que llega la arista.
        peso: costo o distancia de la arista.
        """
        if origen not in self.vertices:
            self.agregar_vertice(origen)
        if destino not in self.vertices:
            self.agregar_vertice(destino)

        self.vertices[origen].agregar_vecino(destino, peso)

        if not self.dirigido:
            self.vertices[destino].agregar_vecino(origen, peso)

    def obtener_vecinos(self, id):
        """
        Obtiene los vecinos de un vértice determinado.

        Parámetros:
        id: identificador del vértice consultado.

        Retorna:
        Una lista de vecinos, o una lista vacía si el vértice no existe.
        """
        vertice = self.vertices.get(id)
        if vertice:
            return vertice.obtener_vecinos()
        return []

    def mostrar(self):
        """
        Muestra por pantalla todos los vértices y sus conexiones.
        """
        for id_vertice in self.vertices:
            vertice = self.vertices[id_vertice]
            conexiones = [
                f"{v}(peso:{vertice.obtener_peso(v)})"
                for v in vertice.obtener_vecinos()
            ]
            print(f"{id_vertice} → {', '.join(conexiones)}")

    def camino_mas_corto_dijkstra(self, inicio, destino):
        """
        Calcula el camino más corto entre dos vértices usando Dijkstra.

        Parámetros:
        inicio: vértice desde donde comienza el recorrido.
        destino: vértice al que se desea llegar.

        Retorna:
        Una tupla con el camino y la distancia total, o None si no existe camino
        o alguno de los vértices no está en el grafo.
        """
        if inicio not in self.vertices or destino not in self.vertices:
            return None

        distancias = {}
        padres = {}

        for ciudad in self.vertices:
            distancias[ciudad] = float("inf")
            padres[ciudad] = None

        distancias[inicio] = 0

        cola_prioridad = [(0, inicio)]

        while cola_prioridad:
            distancia_actual, ciudad_actual = heapq.heappop(cola_prioridad)

            if distancia_actual > distancias[ciudad_actual]:
                continue

            if ciudad_actual == destino:
                break

            for vecino in self.obtener_vecinos(ciudad_actual):
                peso = self.vertices[ciudad_actual].obtener_peso(vecino)
                nueva_distancia = distancia_actual + peso

                if nueva_distancia < distancias[vecino]:
                    distancias[vecino] = nueva_distancia
                    padres[vecino] = ciudad_actual
                    heapq.heappush(cola_prioridad, (nueva_distancia, vecino))

        if distancias[destino] == float("inf"):
            return None

        camino = []
        ciudad = destino

        while ciudad is not None:
            camino.append(ciudad)
            ciudad = padres[ciudad]

        camino.reverse()

        return camino, distancias[destino]

    def rutas_por_ciudad(self, ciudad):
        """
        Lista las rutas directas que salen desde una ciudad o punto del grafo.

        Parámetros:
        ciudad: vértice desde el cual se desean consultar las rutas.

        Retorna:
        Una lista de tuplas con ciudad, vecino y distancia. Si la ciudad no existe,
        retorna una lista vacía.
        """
        if ciudad not in self.vertices:
            return []

        rutas = []

        for vecino in self.obtener_vecinos(ciudad):
            distancia = self.vertices[ciudad].obtener_peso(vecino)
            rutas.append((ciudad, vecino, distancia))

        return rutas

    def bfs_distancias(self, inicio):
        """
        Calcula distancias por cantidad de aristas usando búsqueda en anchura.

        A diferencia de Dijkstra, este método no usa los pesos de las aristas, sino
        la cantidad de pasos necesarios para llegar desde el vértice inicial.

        Parámetros:
        inicio: vértice desde donde empieza el recorrido.

        Retorna:
        Un diccionario con cada vértice alcanzado y su distancia en cantidad de aristas.
        """
        if inicio not in self.vertices:
            return {}

        dist = {inicio: 0}
        cola = deque([inicio])

        while cola:
            actual = cola.popleft()

            for vecino in self.obtener_vecinos(actual):
                if vecino not in dist:
                    dist[vecino] = dist[actual] + 1
                    cola.append(vecino)

        return dist
