import random
import timeit
from bisect import bisect_left


class Comparador:
    """
    Compara algoritmos básicos de búsqueda y ordenamiento.

    La clase incluye búsquedas secuencial y binaria, ordenamiento burbuja,
    ordenamiento por inserción y mediciones simples de tiempo de ejecución.
    """

    def busqueda_secuencial(self, lista, objetivo):
        """
        Busca un valor recorriendo la lista elemento por elemento.

        Parámetros:
        lista: colección de elementos donde se realizará la búsqueda.
        objetivo: valor que se desea encontrar.

        Retorna:
        True si el objetivo está en la lista, o False si no aparece.
        """
        for elemento in lista:
            if elemento == objetivo:
                return True
        return False

    def busqueda_binaria(self, lista_ordenada, objetivo):
        """
        Busca un valor dentro de una lista previamente ordenada.

        Usa bisect_left para ubicar la posición posible del elemento buscado.

        Parámetros:
        lista_ordenada: lista ordenada de menor a mayor.
        objetivo: valor que se desea encontrar.

        Retorna:
        True si el objetivo está en la lista, o False si no aparece.
        """
        posicion = bisect_left(lista_ordenada, objetivo)

        if posicion < len(lista_ordenada) and lista_ordenada[posicion] == objetivo:
            return True

        return False

    def ordenamiento_burbuja(self, lista):
        """
        Ordena una lista usando el método de burbuja.

        El algoritmo compara elementos vecinos e intercambia sus posiciones
        cuando están en el orden incorrecto.

        Parámetros:
        lista: lista de valores a ordenar.

        Retorna:
        Una nueva lista ordenada de menor a mayor.
        """
        datos = lista.copy()

        for i in range(len(datos)):
            for j in range(0, len(datos) - i - 1):
                if datos[j] > datos[j + 1]:
                    datos[j], datos[j + 1] = datos[j + 1], datos[j]

        return datos

    def ordenamiento_insercion(self, lista):
        """
        Ordena una lista usando el método de inserción.

        El algoritmo toma cada elemento y lo ubica en la posición correcta
        dentro de la parte de la lista que ya se encuentra ordenada.

        Parámetros:
        lista: lista de valores a ordenar.

        Retorna:
        Una nueva lista ordenada de menor a mayor.
        """
        datos = lista.copy()

        for i in range(1, len(datos)):
            actual = datos[i]
            j = i - 1

            while j >= 0 and datos[j] > actual:
                datos[j + 1] = datos[j]
                j -= 1

            datos[j + 1] = actual

        return datos

    def medir_busquedas(self):
        """
        Mide y muestra por pantalla el tiempo de las búsquedas implementadas.

        Compara búsqueda secuencial y búsqueda binaria con listas de distintos tamaños.
        """
        tamanos = [100, 1000, 5000]

        for n in tamanos:
            lista = list(range(n))
            objetivo = n - 1

            tiempo_secuencial = timeit.timeit(
                lambda: self.busqueda_secuencial(lista, objetivo),
                number=1000
            )

            tiempo_binaria = timeit.timeit(
                lambda: self.busqueda_binaria(lista, objetivo),
                number=1000
            )

            print(f"Tamaño: {n}")
            print(f"Búsqueda secuencial: {tiempo_secuencial}")
            print(f"Búsqueda binaria: {tiempo_binaria}")
            print()

    def medir_ordenamientos(self):
        """
        Mide y muestra por pantalla el tiempo de los ordenamientos implementados.

        Compara burbuja, inserción y la función sorted() de Python con listas aleatorias.
        """
        tamanos = [100, 500, 1000]

        for n in tamanos:
            lista = random.sample(range(n * 10), n)

            tiempo_burbuja = timeit.timeit(
                lambda: self.ordenamiento_burbuja(lista),
                number=1
            )

            tiempo_insercion = timeit.timeit(
                lambda: self.ordenamiento_insercion(lista),
                number=1
            )

            tiempo_sorted = timeit.timeit(
                lambda: sorted(lista),
                number=1
            )

            print(f"Tamaño: {n}")
            print(f"Burbuja: {tiempo_burbuja}")
            print(f"Inserción: {tiempo_insercion}")
            print(f"sorted(): {tiempo_sorted}")
            print()
