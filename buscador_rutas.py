from collections import deque
from conocimiento import transporte

def buscar_ruta(origen, destino):
    cola = deque()
    cola.append((origen, [origen], None, 0))  
    # (estacion_actual, camino, ruta_actual, transbordos)

    visitados = set()

    while cola:
        estacion, camino, ruta_actual, transbordos = cola.popleft()

        if estacion == destino:
            return camino, transbordos

        estado = (estacion, ruta_actual)
        if estado in visitados:
            continue
        visitados.add(estado)

        for vecino, nueva_ruta in transporte.get(estacion, []):
            nuevos_transbordos = transbordos

            if ruta_actual is not None and ruta_actual != nueva_ruta:
                nuevos_transbordos += 1

            cola.append((vecino, camino + [vecino], nueva_ruta, nuevos_transbordos))

    return None, None