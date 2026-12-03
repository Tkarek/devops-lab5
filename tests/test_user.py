import pytest
from fastapi.testclient import TestClient

from src.main import create_app


@pytest.fixture
def client():
    return TestClient(create_app())


def test_get_existed_user(client):
    response = client.get("/users/1")
    assert response.status_code == 200
    assert response.json() == {"id": 1, "name": "Anna"}


def test_get_missing_user(client):
    response = client.get("/users/99")
    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}


def test_create_user(client):
    user = {"id": 2, "name": "Pavel"}
    response = client.post("/users", json=user)
    assert response.status_code == 201
    assert response.json() == user
    saved_user = client.get("/users/2")
    assert saved_user.status_code == 200
    assert saved_user.json() == user


def test_create_duplicate_user(client):
    response = client.post("/users", json={"id": 1, "name": "Pavel"})
    assert response.status_code == 409
    assert response.json() == {"detail": "User already exists"}
    assert client.get("/users/1").json() == {"id": 1, "name": "Anna"}


def test_create_user_without_name(client):
    response = client.post("/users", json={"id": 2})
    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", "name"]
    assert client.get("/users/2").status_code == 404
