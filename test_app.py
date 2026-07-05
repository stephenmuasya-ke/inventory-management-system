import pytest
from app import app
from data import inventory


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_home(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.get_json()["status"] == "Running"


def test_get_inventory(client):
    response = client.get("/inventory")

    assert response.status_code == 200
    assert isinstance(response.get_json(), list)


def test_get_single_item(client):
    response = client.get("/inventory/1")

    assert response.status_code == 200
    assert response.get_json()["id"] == 1


def test_item_not_found(client):
    response = client.get("/inventory/999")

    assert response.status_code == 404


def test_add_item(client):
    new_item = {
        "barcode": "111111111111",
        "product_name": "Test Product",
        "brand": "Test Brand",
        "price": 100,
        "quantity": 5
    }

    response = client.post("/inventory", json=new_item)

    assert response.status_code == 201
    assert response.get_json()["item"]["product_name"] == "Test Product"


def test_update_item(client):
    update = {
        "price": 999
    }

    response = client.patch("/inventory/1", json=update)

    assert response.status_code == 200
    assert response.get_json()["item"]["price"] == 999


def test_delete_item(client):
    client.post(
        "/inventory",
        json={
            "barcode": "999",
            "product_name": "Delete Me",
            "brand": "Test",
            "price": 20,
            "quantity": 1
        }
    )

    item_id = inventory[-1]["id"]

    response = client.delete(f"/inventory/{item_id}")

    assert response.status_code == 200
    assert response.get_json()["message"] == "Item deleted successfully"