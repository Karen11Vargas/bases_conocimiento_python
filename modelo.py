import pandas as pd
from sklearn.preprocessing import OneHotEncoder
from sklearn.cluster import KMeans
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

def entrenar_modelo():
    datos = pd.read_csv("datos.csv")

    X = datos[["inicio", "destino", "transbordos", "distancia"]]

    preprocesador = ColumnTransformer(
        transformers=[
            ("cat", OneHotEncoder(handle_unknown="ignore"), ["inicio", "destino"]),
            ("num", "passthrough", ["transbordos", "distancia"])
        ]
    )

    modelo = Pipeline(steps=[
        ("preprocesamiento", preprocesador),
        ("cluster", KMeans(n_clusters=3, random_state=42))
    ])

    modelo.fit(X)

    return modelo