class NodoBST:
    """
    Representa un nodo de un árbol binario de búsqueda.

    Cada nodo guarda una clave, el evento asociado a esa clave y las referencias
    hacia sus posibles hijos izquierdo y derecho.
    """

    def __init__(self, clave, evento):
        """
        Inicializa un nodo del árbol binario de búsqueda.

        Parámetros:
        clave: valor usado para ordenar el nodo dentro del árbol.
        evento: evento asociado a la clave guardada en el nodo.
        """
        self.clave = clave
        self.evento = evento
        self.izquierda = None
        self.derecha = None


class BST:
    """
    Árbol binario de búsqueda para almacenar y consultar eventos por clave.

    En este sistema, la clave utilizada normalmente es el id del evento.
    El árbol permite insertar eventos y buscarlos de forma ordenada.
    """

    def __init__(self):
        """
        Inicializa un árbol binario de búsqueda vacío.
        """
        self.raiz = None

    def insertar(self, clave, evento):
        """
        Inserta un evento en el árbol usando una clave de ordenamiento.

        Parámetros:
        clave: valor que determina la posición del evento dentro del árbol.
        evento: evento que se desea guardar.
        """
        self.raiz = self._insertar(self.raiz, clave, evento)

    def _insertar(self, nodo, clave, evento):
        """
        Inserta recursivamente un evento dentro del subárbol recibido.

        Parámetros:
        nodo: nodo actual desde el que se analiza la inserción.
        clave: clave del nuevo evento.
        evento: evento que se desea insertar.

        Retorna:
        El nodo actualizado luego de realizar la inserción.
        """
        if nodo is None:
            return NodoBST(clave, evento)

        if clave < nodo.clave:
            nodo.izquierda = self._insertar(nodo.izquierda, clave, evento)
        elif clave > nodo.clave:
            nodo.derecha = self._insertar(nodo.derecha, clave, evento)

        return nodo

    def buscar(self, clave):
        """
        Busca un evento dentro del árbol a partir de su clave.

        Parámetros:
        clave: valor que se desea encontrar.

        Retorna:
        El evento asociado a la clave, o None si no existe.
        """
        return self._buscar(self.raiz, clave)

    def _buscar(self, nodo, clave):
        """
        Busca recursivamente una clave dentro del subárbol recibido.

        Parámetros:
        nodo: nodo actual desde el que se realiza la búsqueda.
        clave: valor buscado.

        Retorna:
        El evento encontrado, o None si la clave no está en el árbol.
        """
        if nodo is None:
            return None

        if clave == nodo.clave:
            return nodo.evento

        if clave < nodo.clave:
            return self._buscar(nodo.izquierda, clave)

        return self._buscar(nodo.derecha, clave)
