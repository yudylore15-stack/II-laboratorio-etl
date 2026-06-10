import pandas as pd


def detectar_tipo_serie(serie: pd.Series) -> str:
    if serie.dtype == "bool":
        return "booleana"
    if pd.api.types.is_datetime64_any_dtype(serie):
        return "fecha"
    if pd.api.types.is_numeric_dtype(serie):
        return "numerica"
    return "categorica"


def value_counts_serie(serie: pd.Series) -> dict:
    # Incluye nulos como clave None
    conteo = serie.value_counts(dropna=False).to_dict()
    # Convertir numpy types a Python nativos
    return { (None if pd.isna(k) else k): int(v) for k, v in conteo.items() }
