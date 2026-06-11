import pytest

from app.services.analitica_service import obtener_analisis_columna, obtener_perfil_por_id


class FakeResult:
    def mappings(self):
        return self

    def all(self):
        return [{"hp": 35, "id_carta": "xy7-10"}]


class FakeSession:
    def execute(self, query, params=None):
        return FakeResult()

    def close(self):
        pass


class FakeMongoCollection:
    def find_one(self, _query):
        return {"_id": "xy7-10", "nombre": "Pikachu"}


def fake_session_local():
    return FakeSession()


def test_obtener_analisis_columna_valida(monkeypatch):
    monkeypatch.setattr("app.services.analitica_service.SessionLocal", fake_session_local)
    resultado = obtener_analisis_columna("hp")

    assert resultado["columna"] == "hp"
    assert resultado["tipo"] == "numérica"
    assert resultado["count"] == 1
    assert resultado["distinct_count"] == 1
    assert resultado["null_count"] == 0
    assert resultado["value_counts"] == {"35": 1}
    assert resultado["mean"] == 35.0


def test_obtener_analisis_columna_no_existe(monkeypatch):
    class FakeEmptyResult:
        def mappings(self):
            return self

        def all(self):
            return []

    class FakeEmptySession:
        def execute(self, query, params=None):
            return FakeEmptyResult()

        def close(self):
            pass

    def fake_empty_session_local():
        return FakeEmptySession()

    monkeypatch.setattr("app.services.analitica_service.SessionLocal", fake_empty_session_local)

    with pytest.raises(ValueError):
        obtener_analisis_columna("hp")


def test_obtener_perfil_por_id(monkeypatch):
    monkeypatch.setattr("app.services.analitica_service.SessionLocal", fake_session_local)
    monkeypatch.setattr("app.services.analitica_service.cartas_collection", FakeMongoCollection())

    perfil = obtener_perfil_por_id("xy7-10")

    assert perfil["vista_mongo"] == {"nombre": "Pikachu"}
    assert perfil["vista_sql"]["id_carta"] == "xy7-10"
