class Event:
    """
    Representa un evento o incidente dentro del sistema.

    Cada evento guarda la información principal necesaria para identificarlo,
    clasificarlo, asignarle una prioridad y relacionarlo con un origen y un destino.
    """

    def __init__(self, id, timestamp, categoria, prioridad, descripcion, origen, destino):
        """
        Inicializa un nuevo evento con todos sus datos principales.

        Parámetros:
        id: identificador único del evento.
        timestamp: fecha y hora en que se registró el evento.
        categoria: tipo o categoría del evento.
        prioridad: nivel de prioridad del evento.
        descripcion: texto que describe lo ocurrido.
        origen: lugar desde donde parte o se registra el evento.
        destino: lugar asociado como destino del evento.
        """
        self.id = id
        self.timestamp = timestamp
        self.categoria = categoria
        self.prioridad = prioridad
        self.descripcion = descripcion
        self.origen = origen
        self.destino = destino

    def resumen(self):
        """
        Devuelve los datos principales del evento en forma de tupla.

        Retorna:
        Una tupla con id, timestamp, categoría, prioridad, descripción, origen y destino.
        """
        return self.id, self.timestamp, self.categoria, self.prioridad, self.descripcion, self.origen, self.destino
