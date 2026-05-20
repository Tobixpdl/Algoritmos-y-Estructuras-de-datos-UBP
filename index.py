class Index:
    """
    Mantiene índices auxiliares para buscar eventos de manera más rápida.

    Los eventos se indexan por id, por categoría y por origen. Esto evita tener
    que recorrer toda la lista de eventos cada vez que se realiza una consulta.
    """

    def __init__(self):
        """
        Inicializa los diccionarios usados como índices.
        """
        self.indice_id = {}
        self.indice_categoria = {}
        self.indice_origen = {}

    def agregar_evento(self, evento):
        """
        Agrega un evento a los índices disponibles.

        Parámetros:
        evento: evento que se desea indexar por id, categoría y origen.
        """

        # indice por id
        self.indice_id[evento.id] = evento

        # indice por categoria
        if evento.categoria not in self.indice_categoria:
            self.indice_categoria[evento.categoria] = []

        self.indice_categoria[evento.categoria].append(evento)

        # indice por origen
        if evento.origen not in self.indice_origen:
            self.indice_origen[evento.origen] = []

        self.indice_origen[evento.origen].append(evento)

    def buscar_x_id(self, idEvento):
        """
        Busca un evento por su identificador.

        Parámetros:
        idEvento: id del evento buscado.

        Retorna:
        El evento asociado al id, o None si no existe.
        """
        return self.indice_id.get(idEvento)

    def buscar_x_categoria(self, categoria):
        """
        Busca eventos según su categoría.

        Parámetros:
        categoria: categoría que se desea consultar.

        Retorna:
        Una lista de eventos de esa categoría, o una lista vacía si no hay coincidencias.
        """
        return self.indice_categoria.get(categoria, [])

    def buscar_x_origen(self, origen):
        """
        Busca eventos según su origen.

        Parámetros:
        origen: lugar de origen que se desea consultar.

        Retorna:
        Una lista de eventos de ese origen, o una lista vacía si no hay coincidencias.
        """
        return self.indice_origen.get(origen, [])
