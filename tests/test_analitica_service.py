import pandas as pd
import pytest

from app.services import analitica_service as svc


def test_obtener_analisis_columna_numerica(monkeypatch):
    df = pd.DataFrame({"valor": [1, 2, 3, None, 5]})

    monkeypatch.setattr(svc, "_cargar_df_sql", lambda: df)

    res = svc.obtener_analisis_columna("valor")

    assert res["columna"] == "valor"
    assert res["tipo"] == "numerica"
    assert res["nulos"] == 1
    assert res["min"] == 1.0


def test_obtener_analisis_columna_categorica(monkeypatch):
    df = pd.DataFrame({"cat": ["a", "b", "a", None]})
    monkeypatch.setattr(svc, "_cargar_df_sql", lambda: df)

    res = svc.obtener_analisis_columna("cat")

    assert res["columna"] == "cat"
    assert res["tipo"] == "categorica"
    assert res["nulos"] == 1
    assert res["valores_unicos"] == 2


def test_nombre_columna_invalido(monkeypatch):
    df = pd.DataFrame({"x": [1, 2]})
    monkeypatch.setattr(svc, "_cargar_df_sql", lambda: df)

    with pytest.raises(ValueError):
        svc.obtener_analisis_columna("")
