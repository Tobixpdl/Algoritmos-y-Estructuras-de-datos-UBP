from collections import deque
import heapq
from index import Index
from text_analyzer import TextAnalyzer


class EventStore:
    """
    Administra el almacenamiento, consulta y atención de eventos.

    La clase guarda los eventos en una lista general, mantiene una cola por orden
    de llegada, una cola de prioridad y un índice para acelerar búsquedas por id,
    categoría y origen.
    """

    def __init__(self):
        """
        Inicializa las estructuras principales del sistema de eventos.

        Se crean una lista de eventos, una cola de prioridad, una cola de llegada
        y un índice auxiliar para realizar búsquedas rápidas.
        """
        self.eventos = []
        self.cola_prioridad = []
        self.cola_llegada = deque()
        self.index = Index()

    def agregar_evento(self, evento):
        """
        Agrega un evento a todas las estructuras de almacenamiento.

        El evento se guarda en la lista general, en la cola por llegada, en la cola
        de prioridad y en el índice. La prioridad se guarda en negativo para que
        heapq atienda primero los eventos de mayor prioridad numérica.

        Parámetros:
        evento: evento que se desea registrar.

        Retorna:
        Un mensaje indicando que el evento fue agregado.
        """
        self.eventos.append(evento)
        heapq.heappush(self.cola_prioridad, (-evento.prioridad, evento.timestamp, evento.id, evento))
        self.cola_llegada.append(evento)
        self.index.agregar_evento(evento)
        return "evento agregado"

    def listar_eventos(self):
        """
        Genera un texto con el resumen de todos los eventos registrados.

        Retorna:
        Una cadena de texto con un evento por línea.
        """
        eventos = ""
        for e in self.eventos:
            eventos += f"{e.resumen()} \n"
        return eventos

    def consultar_evento(self, idEvento):
        """
        Consulta un evento por su identificador.

        Parámetros:
        idEvento: id del evento que se desea buscar.

        Retorna:
        El resumen del evento si existe, o un mensaje si no fue encontrado.
        """
        evento = self.index.buscar_x_id(idEvento)
        if evento is not None:
            return evento.resumen()
        return "No existe el evento"

    def listar_x_categoria(self, categoria):
        """
        Lista los eventos que pertenecen a una categoría determinada.

        Parámetros:
        categoria: categoría usada como criterio de búsqueda.

        Retorna:
        Una lista con los resúmenes de los eventos encontrados.
        """
        eventos = self.index.buscar_x_categoria(categoria)

        return [e.resumen() for e in eventos]

    def buscar_patrones(self, patrones):
        """
        Busca palabras o patrones dentro de las descripciones de los eventos.

        Parámetros:
        patrones: lista de palabras o fragmentos de texto a detectar.

        Retorna:
        Una lista de alertas generada por TextAnalyzer.
        """
        analizador = TextAnalyzer()
        return analizador.buscar_patrones(self.eventos, patrones)

    def listar_x_prioridad(self):
        """
        Lista los eventos según su prioridad sin modificar la cola original.

        Retorna:
        Una lista con los resúmenes de los eventos ordenados por prioridad.
        """
        copia = self.cola_prioridad.copy()
        resultado = []

        while copia:
            prioridad, timestamp, id_evento, evento = heapq.heappop(copia)
            resultado.append(evento.resumen())

        return resultado

    def listar_x_llegada(self):
        """
        Lista los eventos según el orden en que fueron agregados.

        Retorna:
        Una lista con los resúmenes de los eventos en orden de llegada.
        """
        return [evento.resumen() for evento in self.cola_llegada]

    def atender_evento(self):
        """
        Atiende el primer evento registrado según el orden de llegada.

        Retorna:
        El resumen del evento atendido, o un mensaje si no hay eventos disponibles.
        """
        if len(self.cola_llegada) == 0:
            return "no hay eventos"

        evento = self.cola_llegada.popleft()

        return evento.resumen()

    def atender_evento_prioritario(self):
        """
        Atiende el evento con mayor prioridad.

        Retorna:
        El resumen del evento prioritario atendido, o un mensaje si no hay eventos
        en la cola de prioridad.
        """
        if len(self.cola_prioridad) == 0:
            return "no hay eventos prioritarios"

        prioridad, timestamp, id_evento, evento = heapq.heappop(self.cola_prioridad)
        return evento.resumen()
