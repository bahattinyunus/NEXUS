from fastapi.testclient import TestClient

from backend.app.main import app


client = TestClient(app)


def test_health_status_ok():
    response = client.get("/health")
    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "online"


