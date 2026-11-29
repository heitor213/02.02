from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def _valid_body():
    return {
        "event": "review_created",
        "payload": {
            "id": "00000000-0000-0000-0000-000000000001",
            "user_id": 1,
            "item_id": 10,
            "rating": 5,
            "text": "Отличный товар, рекомендую!",
            "created_at": "2026-09-14T10:00:00Z",
        },
    }


def test_webhook_ok():
    r = client.post("/api/webhooks/review_created", json=_valid_body())
    assert r.status_code == 200
    assert r.json() == {"status": "received"}


def test_webhook_bad_payload():
    r = client.post("/api/webhooks/review_created", json={"event": "x"})
    assert r.status_code == 422