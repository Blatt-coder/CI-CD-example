import pytest

from app.main import app


@pytest.fixture
def client():
    return app.test_client()


def test_small_order_returns_price_10(client):
    response = client.get("/price?size=small")

    assert response.status_code == 200
    assert response.get_json()["price"] == 10


def test_extra_shot_is_added_to_price(client):
    response = client.get("/price?size=large&extra_shot=true")
    data = response.get_json()

    assert response.status_code == 200
    assert data["price"] == 17
    assert data["extra_shot"] is True


def test_unknown_size_returns_400(client):
    response = client.get("/price?size=huge")

    assert response.status_code == 400
    assert "error" in response.get_json()


def test_missing_size_returns_400(client):
    response = client.get("/price")

    assert response.status_code == 400
    assert "error" in response.get_json()
