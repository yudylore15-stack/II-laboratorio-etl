import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services import analitica_service as svc


@pytest.fixture(autouse=True)
def mock_services(monkeypatch):
    # El controlador importa las funciones directamente; parcheamos en el módulo del controlador
    monkeypatch.setattr(
        "app.controllers.analitica_controller.obtener_analisis_columna",
        lambda nombre: {
            "columna": nombre,
            "tipo": "categorica",
            "nulos": 0,
            "valores_unicos": 2,
        },
    )

    monkeypatch.setattr(
        "app.controllers.analitica_controller.obtener_perfil_por_id",
        lambda pid: {
            "id": pid,
            "vista_mongo": {"_id": pid},
            "vista_sql": {"id_carta": pid},
        },
    )


def test_endpoint_analitica_columna():
    client = TestClient(app)
    r = client.get("/api/v1/analitica/columna/testcol")
    assert r.status_code == 200
    data = r.json()
    assert data["columna"] == "testcol"


def test_endpoint_perfil():
    client = TestClient(app)
    r = client.get("/api/v1/perfil/abc123")
    assert r.status_code == 200
    data = r.json()
    assert data["id"] == "abc123"
