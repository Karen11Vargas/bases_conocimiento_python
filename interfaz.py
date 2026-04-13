from conocimiento import transporte
from buscador_rutas import buscar_ruta
import pandas as pd

def iniciar(modelo):
    print("=== SISTEMA DE TRANSPORTE (NO SUPERVISADO) ===")
    print("Estaciones:", ", ".join(transporte.keys()))
    print()

    origen = input("Ingrese origen: ").strip().upper()
    destino = input("Ingrese destino: ").strip().upper()

    if origen not in transporte or destino not in transporte:
        print("Error: estación inválida.")
        return

    camino, transbordos = buscar_ruta(origen, destino)

    if camino is None:
        print("No hay ruta disponible")
        return

    # Estimación simple de distancia (puedes mejorarla)
    distancia = len(camino) * 5

    nuevo_viaje = pd.DataFrame({
        "inicio": [origen],
        "destino": [destino],
        "transbordos": [transbordos],
        "distancia": [distancia]
    })

    cluster = modelo.predict(nuevo_viaje)[0]

    # Interpretación de clusters
    if cluster == 0:
        tiempo = "Corto (5-10 min)"
    elif cluster == 1:
        tiempo = "Medio (10-20 min)"
    else:
        tiempo = "Largo (20+ min)"

    print("\n=== RESULTADO ===")
    print("Ruta:", " -> ".join(camino))
    print("Transbordos:", transbordos)
    print("Grupo de viaje:", cluster)
    print("Tiempo estimado:", tiempo)