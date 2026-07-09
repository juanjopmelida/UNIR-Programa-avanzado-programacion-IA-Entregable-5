from fastapi.testclient import TestClient

from api import app


client = TestClient(app)


def test_root_returns_app_metadata():
    response = client.get("/")

    assert response.status_code == 200

    data = response.json()

    assert data["app"] == "Agente RAG Entregable 5"
    assert "/health" in data["routes"]
    assert "/ask" in data["routes"]


def test_ask_requires_question():
    response = client.post("/ask", json={})

    assert response.status_code == 422