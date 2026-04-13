import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.tree import DecisionTreeRegressor

def entrenar_modelo():
    datos = pd.read_csv("datos.csv")

    X = datos[["inicio", "destino", "transbordos"]]
    y = datos["tiempo_min"]

    preprocesador = ColumnTransformer(
        transformers=[
            ("cat", OneHotEncoder(handle_unknown="ignore"), ["inicio", "destino"]),
            ("num", "passthrough", ["transbordos"])
        ]
    )

    modelo = Pipeline(steps=[
        ("preprocesamiento", preprocesador),
        ("regresion", DecisionTreeRegressor(random_state=42))
    ])

    modelo.fit(X, y)
    return modelo