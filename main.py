from modelo import entrenar_modelo
from interfaz import iniciar

def main():
    modelo = entrenar_modelo()
    iniciar(modelo)

if __name__ == "__main__":
    main()