from collections import Counter
from typing import Any, Dict

import pandas as pd


def detectar_tipo_serie(values: pd.Series) -> str:
    if values.dropna().empty:
        return "desconocido"

    if values.dropna().isin([True, False]).all() or values.dropna().isin([0, 1]).all():
        return "booleana"

    if pd.api.types.is_numeric_dtype(values):
        return "numérica"
    try:
        values.dropna().astype(float)
        return "numérica"
    except Exception:
        pass

    if pd.api.types.is_datetime64_any_dtype(values):
        return "fecha"
    try:
        pd.to_datetime(values.dropna(), errors="raise")
        return "fecha"
    except Exception:
        pass

    return "categórica"


def calcular_range_numerico(series: pd.Series) -> Dict[str, Any]:
    if series.dropna().empty:
        return {"mean": None, "median": None, "std": None, "min": None, "max": None}
    return {
        "mean": float(series.mean()),
        "median": float(series.median()),
        "std": float(series.std(ddof=0)),
        "min": float(series.min()),
        "max": float(series.max()),
    }


def calcular_range_fecha(series: pd.Series) -> Dict[str, Any]:
    if series.dropna().empty:
        return {"mean": None, "median": None, "std": None, "min": None, "max": None}
    fechas = pd.to_datetime(series.dropna(), errors="coerce")
    return {
        "mean": None,
        "median": None,
        "std": None,
        "min": fechas.min().isoformat(),
        "max": fechas.max().isoformat(),
    }


def value_counts(series: pd.Series) -> Dict[str, int]:
    return dict(Counter(series.dropna().astype(str).tolist()))


def distinct_count(series: pd.Series) -> int:
    return int(series.dropna().nunique())


def null_count(series: pd.Series) -> int:
    return int(series.isna().sum())
