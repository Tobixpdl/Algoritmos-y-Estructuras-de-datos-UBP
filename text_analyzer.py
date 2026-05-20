class TextAnalyzer:
    """
    Analiza textos de eventos para detectar patrones o palabras importantes.

    En este sistema, los patrones permiten identificar eventos que pueden funcionar
    como alertas, por ejemplo incendios, robos, emergencias o accidentes.
    """

    def buscar_patrones(self, eventos, patrones):
        """
        Busca patrones dentro de las descripciones de una lista de eventos.

        Parámetros:
        eventos: lista de eventos que se desea analizar.
        patrones: lista de palabras o fragmentos de texto a buscar.

        Retorna:
        Una lista de diccionarios con la información de cada coincidencia encontrada.
        """
        alertas = []

        for evento in eventos:
            descripcion = evento.descripcion.lower()

            for patron in patrones:
                if patron.lower() in descripcion:
                    alertas.append({
                        "id_evento": evento.id,
                        "patron_detectado": patron,
                        "descripcion": evento.descripcion,
                        "prioridad": evento.prioridad
                    })

        return alertas
