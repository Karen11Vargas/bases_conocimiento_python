from conocimiento import transporte
from buscador_rutas import buscar_ruta

def iniciar(modelo):
    print("=== SISTEMA DE TRANSPORTE ===")
    print("Estaciones disponibles:", ", ".join(transporte.keys()))
    print()

    origen = input("Ingrese origen: ").strip().upper()
    destino = input("Ingrese destino: ").strip().upper()

    # Validación
    if origen not in transporte or destino not in transporte:
        print("Error: estación inválida.")
        return

    # Buscar ruta
    camino, transbordos = buscar_ruta(origen, destino)

    if camino is None:
        print("No se encontró una ruta disponible.")
        return

    # Preparar datos para el modelo
    import pandas as pd
    nuevo_viaje = pd.DataFrame({
        "inicio": [origen],
        "destino": [destino],
        "transbordos": [transbordos]
    })

    # Predicción
    tiempo_estimado = modelo.predict(nuevo_viaje)[0]

    # Mostrar resultado
    print("\n=== RESULTADO ===")
    print("Ruta encontrada:")
    print(" -> ".join(camino))
    print(f"Transbordos: {transbordos}")
    print(f"Tiempo estimado: {round(tiempo_estimado)} minutos")