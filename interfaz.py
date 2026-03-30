from buscador_rutas import mejor_ruta
from conocimiento import transporte

def iniciar():
    print("=== SISTEMA DE TRANSPORTE ===")
    print("Estaciones:", ", ".join(transporte.keys()))
    print()

    origen = input("Ingrese origen: ").strip().upper()
    destino = input("Ingrese destino: ").strip().upper()

    if origen not in transporte or destino not in transporte:
        print("Estación inválida")
        return

    camino, tiempo, transbordos, _ = mejor_ruta(origen, destino)

    if camino:
        print("\nRuta encontrada:")
        print(" -> ".join(camino))
        print(f"Tiempo total: {tiempo} minutos")
        print(f"Transbordos: {transbordos}")
    else:
        print("No hay ruta disponible")