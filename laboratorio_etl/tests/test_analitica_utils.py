import pandas as pd

from app.services.analitica_utils import calcular_range_numerico, detectar_tipo_serie, distinct_count, null_count, value_counts


def test_detectar_tipo_serie_numerica():
    assert detectar_tipo_serie(pd.Series([10, 20, 30])) == "numérica"


def test_detectar_tipo_serie_fecha():
    assert detectar_tipo_serie(pd.Series(["2024-01-01", "2024-02-01"])) == "fecha"


def test_detectar_tipo_serie_booleana():
    assert detectar_tipo_serie(pd.Series([True, False, True])) == "booleana"


def test_detectar_tipo_serie_categorica():
    assert detectar_tipo_serie(pd.Series(["Pikachu", "Charmander"])) == "categórica"


def test_calcular_range_numerico():
    resultado = calcular_range_numerico(pd.Series([10, 20, 30]))
    assert resultado["mean"] == 20.0
    assert resultado["median"] == 20.0
    assert resultado["min"] == 10
    assert resultado["max"] == 30


def test_value_counts_and_distinct_null_count():
    serie = pd.Series(["a", "b", "a", None])
    assert value_counts(serie) == {"a": 2, "b": 1}
    assert distinct_count(serie) == 2
    assert null_count(serie) == 1
