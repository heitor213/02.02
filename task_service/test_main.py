from fastapi.testclient import TestClient

from main import app
from storage import storage

client = TestClient(app)


def setup_function(_):
    storage.clear()


def test_create_review_returns_201():
    r = client.post(
        "/api/reviews",
        json={"user_id": 1, "item_id": 10, "rating": 5, "text": "Отличный курс, всё понравилось!"},
    )
    assert r.status_code == 201
    data = r.json()
    assert data["rating"] == 5
    assert data["item_id"] == 10


def test_validation_error():
    r = client.post(
        "/api/reviews",
        json={"user_id": 1, "item_id": 10, "rating": 6, "text": "Плохо"},
    )
    assert r.status_code == 422