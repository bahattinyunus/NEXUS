from fastapi.testclient import TestClient

from backend.app.main import app


client = TestClient(app)


def test_ingest_and_search_roundtrip():
    # 1) ingest a knowledge item
    item = {
        "id": "test-book-1",
        "title": "Umutlu Distopya",
        "description": "Karanlık bir gelecekte umut arayan karakterler.",
        "source": "demo://test",
        "tags": ["distopia", "umut"],
    }
    ingest_resp = client.post("/ingest/item", json=item)
    assert ingest_resp.status_code == 200

    # 2) run semantic search with a related query
    search_resp = client.post(
        "/search/semantic",
        json={"query": "umut dolu distopik hikaye", "top_k": 3},
    )
    assert search_resp.status_code == 200
    payload = search_resp.json()

    assert "items" in payload
    assert "scores" in payload
    assert len(payload["items"]) == len(payload["scores"]) > 0


