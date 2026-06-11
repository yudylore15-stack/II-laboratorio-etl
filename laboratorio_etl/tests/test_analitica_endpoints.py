from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_analitica_columna_route_exists(monkeypatch):
    sample_response = {
        "columna": "hp",
        "tipo": "numérica",
        "count": 0,
        "distinct_count": 0,
        "null_count": 0,
        "mean": None,
        "median": None,
        "std": None,
        "min": None,
        "max": None,
        "value_counts": {}
    }

    def fake_obtener_analisis_columna(nombre):
        assert nombre == "hp"
        return sample_response

    monkeypatch.setattr("app.controllers.analitica_controller.obtener_analisis_columna", fake_obtener_analisis_columna)

    response = client.get("/api/v1/analitica/columna/hp")
    assert response.status_code == 200
    assert response.json() == sample_response


def test_analitica_columna_route_invalid_column(monkeypatch):
    def fake_obtener_analisis_columna(nombre):
        raise ValueError("Columna 'hp!' no es válida para análisis")

    monkeypatch.setattr("app.controllers.analitica_controller.obtener_analisis_columna", fake_obtener_analisis_columna)

    response = client.get("/api/v1/analitica/columna/hp!")
    assert response.status_code == 404
    assert response.json()["detail"] == "Columna 'hp!' no es válida para análisis"


def test_perfil_route_exists(monkeypatch):
    sample_profile = {
        "vista_mongo": {"name": "Pikachu"},
        "vista_sql": {"id_carta": "xy7-10", "nombre": "Pikachu"}
    }

    def fake_obtener_perfil_por_id(id_valor):
        assert id_valor == "xy7-10"
        return sample_profile

    monkeypatch.setattr("app.controllers.analitica_controller.obtener_perfil_por_id", fake_obtener_perfil_por_id)

    response = client.get("/api/v1/perfil/xy7-10")
    assert response.status_code == 200
    assert response.json() == sample_profile


def test_perfil_route_not_found(monkeypatch):
    def fake_obtener_perfil_por_id(id_valor):
        raise ValueError("Perfil 'xy7-10' no encontrado")

    monkeypatch.setattr("app.controllers.analitica_controller.obtener_perfil_por_id", fake_obtener_perfil_por_id)

    response = client.get("/api/v1/perfil/xy7-10")
    assert response.status_code == 404
    assert response.json()["detail"] == "Perfil 'xy7-10' no encontrado"
