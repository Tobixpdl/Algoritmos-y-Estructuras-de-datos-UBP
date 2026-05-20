# main.py

from event import Event
from event_store import EventStore
from rsa_demo import RSADemo
from comparador import Comparador
from router import Router
from bst import BST


def titulo(texto):
    print("\n" + "=" * 70)
    print(texto)
    print("=" * 70)


def mostrar_lista_eventos(eventos):
    for evento in eventos:
        print(evento.resumen())


def crear_eventos():
    return [
        Event(
            4,
            "2026-05-11 10:00",
            "seguridad",
            5,
            "Incendio en zona norte",
            "Base Central",
            "Zona Norte"
        ),
        Event(
            1,
            "2026-05-11 10:15",
            "transito",
            2,
            "Demora por tránsito pesado",
            "Zona Norte",
            "Centro"
        ),
        Event(
            6,
            "2026-05-11 10:30",
            "salud",
            4,
            "Emergencia médica reportada",
            "Centro",
            "Hospital"
        ),
        Event(
            2,
            "2026-05-11 10:45",
            "seguridad",
            3,
            "Posible robo cerca de estación",
            "Base Central",
            "Estación"
        ),
        Event(
            5,
            "2026-05-11 11:00",
            "clima",
            1,
            "Lluvia leve durante la tarde",
            "Centro",
            "Zona Sur"
        ),
        Event(
            3,
            "2026-05-11 11:20",
            "salud",
            6,
            "Accidente con heridos en avenida principal",
            "Zona Sur",
            "Hospital"
        ),
    ]


def cargar_store(eventos):
    store = EventStore()

    for evento in eventos:
        print(store.agregar_evento(evento))

    return store


def probar_event_store(store):
    titulo("1. ALMACENAMIENTO Y CONSULTA DE EVENTOS")

    print("\n--- Listar todos los eventos ---")
    print(store.listar_eventos())

    print("\n--- Consultar evento existente por ID: 6 ---")
    print(store.consultar_evento(6))

    print("\n--- Consultar evento inexistente por ID: 99 ---")
    print(store.consultar_evento(99))

    print("\n--- Listar por categoría: seguridad ---")
    print(store.listar_x_categoria("seguridad"))

    print("\n--- Listar por categoría: salud ---")
    print(store.listar_x_categoria("salud"))

    print("\n--- Listar por categoría inexistente ---")
    print(store.listar_x_categoria("educacion"))


def probar_index(store):
    titulo("2. ÍNDICES / HASHING CON DICCIONARIOS")

    print("\n--- Buscar por ID desde el índice: 4 ---")
    print(store.index.buscar_x_id(4).resumen())

    print("\n--- Buscar por ID inexistente desde el índice: 99 ---")
    print(store.index.buscar_x_id(99))

    print("\n--- Buscar por categoría desde el índice: seguridad ---")
    eventos_seguridad = store.index.buscar_x_categoria("seguridad")
    mostrar_lista_eventos(eventos_seguridad)

    print("\n--- Buscar por origen desde el índice: Base Central ---")
    eventos_base = store.index.buscar_x_origen("Base Central")
    mostrar_lista_eventos(eventos_base)

    print("\n--- Buscar por origen inexistente desde el índice ---")
    print(store.index.buscar_x_origen("Aeropuerto"))


def probar_patrones(store):
    titulo("3. BÚSQUEDA DE PATRONES EN TEXTOS")

    patrones = ["incendio", "robo", "emergencia", "accidente"]

    print("\n--- Patrones buscados ---")
    print(patrones)

    print("\n--- Alertas encontradas ---")
    print(store.buscar_patrones(patrones))

    print("\n--- Patrón que no aparece ---")
    print(store.buscar_patrones(["explosion"]))


def probar_cola_llegada(eventos):
    titulo("4. COLA POR ORDEN DE LLEGADA")

    store = cargar_store(eventos)

    print("\n--- Cola por llegada inicial ---")
    print(store.listar_x_llegada())

    print("\n--- Atender primer evento por llegada ---")
    print(store.atender_evento())

    print("\n--- Atender segundo evento por llegada ---")
    print(store.atender_evento())

    print("\n--- Cola por llegada después de atender dos eventos ---")
    print(store.listar_x_llegada())


def probar_cola_prioridad(eventos):
    titulo("5. COLA DE PRIORIDAD CON HEAPQ")

    store = cargar_store(eventos)

    print("\n--- Cola de prioridad inicial ---")
    print(store.listar_x_prioridad())

    print("\n--- Atender evento más prioritario ---")
    print(store.atender_evento_prioritario())

    print("\n--- Atender siguiente evento más prioritario ---")
    print(store.atender_evento_prioritario())

    print("\n--- Cola de prioridad después de atender dos eventos ---")
    print(store.listar_x_prioridad())


def probar_bst(eventos):
    titulo("6. ÁRBOL BINARIO DE BÚSQUEDA")

    arbol = BST()

    print("\n--- Insertar eventos en BST usando el ID como clave ---")

    for evento in eventos:
        arbol.insertar(evento.id, evento)
        print(f"Evento insertado en BST con ID {evento.id}")

    print("\n--- Buscar evento existente en BST: ID 4 ---")
    evento = arbol.buscar(4)

    if evento is not None:
        print(evento.resumen())
    else:
        print("No encontrado")

    print("\n--- Buscar evento existente en BST: ID 1 ---")
    evento = arbol.buscar(1)

    if evento is not None:
        print(evento.resumen())
    else:
        print("No encontrado")

    print("\n--- Buscar evento inexistente en BST: ID 99 ---")
    evento = arbol.buscar(99)

    if evento is not None:
        print(evento.resumen())
    else:
        print("No encontrado")


def construir_router(eventos):
    router = Router(dirigido=False)

    pesos = {
        ("Base Central", "Zona Norte"): 6,
        ("Zona Norte", "Centro"): 4,
        ("Centro", "Hospital"): 3,
        ("Base Central", "Estación"): 8,
        ("Centro", "Zona Sur"): 7,
        ("Zona Sur", "Hospital"): 2,
    }

    for evento in eventos:
        clave = (evento.origen, evento.destino)
        peso = pesos.get(clave, 1)
        router.agregar_arista(evento.origen, evento.destino, peso)

    # Rutas extra para probar caminos alternativos
    router.agregar_arista("Estación", "Hospital", 2)
    router.agregar_arista("Zona Norte", "Hospital", 12)
    router.agregar_arista("Base Central", "Centro", 20)

    return router


def probar_router(eventos):
    titulo("7. GRAFO DE RUTAS Y DIJKSTRA")

    router = construir_router(eventos)

    print("\n--- Mostrar grafo completo ---")
    router.mostrar()

    print("\n--- Vecinos de Base Central ---")
    print(router.obtener_vecinos("Base Central"))

    print("\n--- Vecinos de Centro ---")
    print(router.obtener_vecinos("Centro"))

    print("\n--- Rutas por ciudad: Base Central ---")
    print(router.rutas_por_ciudad("Base Central"))

    print("\n--- Rutas por ciudad: Centro ---")
    print(router.rutas_por_ciudad("Centro"))

    print("\n--- Rutas por ciudad inexistente ---")
    print(router.rutas_por_ciudad("Aeropuerto"))

    print("\n--- Camino más corto: Base Central -> Hospital ---")
    print(router.camino_mas_corto_dijkstra("Base Central", "Hospital"))

    print("\n--- Camino más corto: Zona Norte -> Zona Sur ---")
    print(router.camino_mas_corto_dijkstra("Zona Norte", "Zona Sur"))

    print("\n--- Camino más corto con origen inexistente ---")
    print(router.camino_mas_corto_dijkstra("Aeropuerto", "Hospital"))

    print("\n--- Camino más corto con destino inexistente ---")
    print(router.camino_mas_corto_dijkstra("Base Central", "Aeropuerto"))


def probar_rsa(eventos):
    titulo("8. RSA DEMOSTRATIVO")

    rsa = RSADemo()

    evento = eventos[0]
    texto_original = evento.descripcion

    texto_cifrado = rsa.encriptar(texto_original)
    texto_descifrado = rsa.desencriptar(texto_cifrado)

    print("\n--- Clave pública ---")
    print(rsa.obtener_clave_publica())

    print("\n--- Clave privada ---")
    print(rsa.obtener_clave_privada())

    print("\n--- Descripción original ---")
    print(texto_original)

    print("\n--- Descripción cifrada ---")
    print(texto_cifrado)

    print("\n--- Descripción descifrada ---")
    print(texto_descifrado)

    print("\n--- Verificación ---")
    print("Coincide con el original:", texto_original == texto_descifrado)


def probar_comparador():
    comparador = Comparador()

    lista = [6, 2, 4, 1, 5, 3]
    lista_ordenada = sorted(lista)

    print("Lista original:")
    print(lista)

    print("\nLista ordenada:")
    print(lista_ordenada)

    print("\n--- Búsqueda secuencial de ID existente: 6 ---")
    print(comparador.busqueda_secuencial(lista, 6))

    print("\n--- Búsqueda secuencial de ID inexistente: 99 ---")
    print(comparador.busqueda_secuencial(lista, 99))

    print("\n--- Búsqueda binaria de ID existente: 6 ---")
    print(comparador.busqueda_binaria(lista_ordenada, 6))

    print("\n--- Búsqueda binaria de ID inexistente: 99 ---")
    print(comparador.busqueda_binaria(lista_ordenada, 99))

    print("\n--- Ordenamiento burbuja ---")
    print(comparador.ordenamiento_burbuja(lista))

    print("\n--- Ordenamiento inserción ---")
    print(comparador.ordenamiento_insercion(lista))

    print("\n--- Comparación con sorted() ---")
    print(sorted(lista))

    print("\n--- Mediciones de búsquedas con timeit ---")
    comparador.medir_busquedas()

    print("\n--- Mediciones de ordenamientos con timeit ---")
    comparador.medir_ordenamientos()

def main():
    titulo("SISTEMA DE EVENTOS, INCIDENTES Y RUTAS")

    eventos = crear_eventos()
    store = cargar_store(eventos)

    probar_event_store(store)
    probar_index(store)
    probar_patrones(store)

    # Uso stores separados para que las pruebas de atención no se pisen entre sí.
    probar_cola_llegada(eventos)
    probar_cola_prioridad(eventos)

    probar_bst(eventos)
    probar_router(eventos)
    probar_rsa(eventos)
    probar_comparador()

    titulo("FIN DE LAS PRUEBAS")


if __name__ == "__main__":
    main()