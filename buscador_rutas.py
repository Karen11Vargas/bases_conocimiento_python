import heapq
from conocimiento import transporte

PENALIZACION_TRANSBORDO = 5

def mejor_ruta(origen, destino):
    cola = []
    # (costo_total, estacion, ruta_actual, camino, tiempo_real, transbordos)
    heapq.heappush(cola, (0, origen, None, [origen], 0, 0))

    visitados = {}

    while cola:
        costo, estacion, ruta_actual, camino, tiempo_real, transbordos = heapq.heappop(cola)

        if estacion == destino:
            return camino, tiempo_real, transbordos, costo

        estado = (estacion, ruta_actual)
        if estado in visitados and visitados[estado] <= costo:
            continue
        visitados[estado] = costo

        for vecino, tiempo, nueva_ruta in transporte.get(estacion, []):
            nuevo_tiempo = tiempo_real + tiempo
            nuevo_costo = costo + tiempo
            nuevos_transbordos = transbordos

            if ruta_actual and ruta_actual != nueva_ruta:
                nuevo_costo += PENALIZACION_TRANSBORDO
                nuevos_transbordos += 1

            heapq.heappush(
                cola,
                (
                    nuevo_costo,
                    vecino,
                    nueva_ruta,
                    camino + [vecino],
                    nuevo_tiempo,
                    nuevos_transbordos
                )
            )

    return None, None, None, None