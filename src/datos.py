"""Carga del conjunto de datos AI4I 2020 Predictive Maintenance (UCI id 601)."""
import pandas as pd


def cargar_datos() -> pd.DataFrame:
    """Devuelve las 10.000 filas del dataset en un DataFrame."""
    from ucimlrepo import fetch_ucirepo  # en Colab: !pip install ucimlrepo
    ds = fetch_ucirepo(id=601)
    return pd.concat([ds.data.features, ds.data.targets], axis=1)


if __name__ == "__main__":
    df = cargar_datos()
    print(df.head())
    print(df.shape)
