
import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.main import app


@pytest.fixture
def client():
    test_engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool
    )

    TestingSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=test_engine
    )

    Base.metadata.create_all(bind=test_engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=test_engine)
    test_engine.dispose()


def test_create_product(client):
    response = client.post(
        "/products",
        json={
            "name": "Laptop",
            "description": "Dell Inspiron Laptop",
            "price": 55000,
            "quantity": 10,
            "category": "Electronics"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == "Laptop"
    assert data["price"] == 55000
    assert data["quantity"] == 10
    assert "id" in data


def test_get_products(client):
    client.post(
        "/products",
        json={
            "name": "Mouse",
            "description": "Wireless Mouse",
            "price": 500,
            "quantity": 20,
            "category": "Accessories"
        }
    )

    response = client.get("/products")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["name"] == "Mouse"



def test_update_product(client):
    create_response = client.post(
        "/products",
        json={
            "name": "Keyboard",
            "description": "Mechanical Keyboard",
            "price": 1500,
            "quantity": 5,
            "category": "Accessories"
        }
    )

    product_id = create_response.json()["id"]

    response = client.put(
        f"/products/{product_id}",
        json={
            "name": "Gaming Keyboard",
            "description": "RGB Mechanical Keyboard",
            "price": 2500,
            "quantity": 8,
            "category": "Accessories"
        }
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Gaming Keyboard"
    assert response.json()["price"] == 2500



def test_delete_product(client):
    create_response = client.post(
        "/products",
        json={
            "name": "Monitor",
            "description": "LED Monitor",
            "price": 12000,
            "quantity": 4,
            "category": "Electronics"
        }
    )

    product_id = create_response.json()["id"]

    # Delete product
    response = client.delete(f"/products/{product_id}")

    assert response.status_code == 200
    assert response.json()["message"] == "Product deleted successfully"

    # Verify deleted product using GET by ID
    get_response = client.get(f"/products/{product_id}")

    assert get_response.status_code == 404
    assert get_response.json()["detail"] == "Product not found"


def test_get_product_by_id(client):
    create_response = client.post(
        "/products",
        json={
            "name": "Laptop",
            "description": "HP Laptop",
            "price": 45000,
            "quantity": 5,
            "category": "Electronics"
        }
    )

    product_id = create_response.json()["id"]

    response = client.get(f"/products/{product_id}")

    assert response.status_code == 200
    assert response.json()["name"] == "Laptop"


def test_get_product_not_found(client):
    response = client.get("/products/999999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Product not found"


def test_search_product_not_found(client):
    response = client.get("/products?search=ABC")

    assert response.status_code == 404
    assert response.json()["detail"] == (
        "No products found matching your search criteria"
    )



def test_category_not_found(client):
    response = client.get("/products?category=Furniture")

    assert response.status_code == 404
    assert response.json()["detail"] == (
        "No products found matching your search criteria"
    )



def test_filter_products_by_category(client):
    client.post(
        "/products",
        json={
            "name": "Mobile",
            "description": "Vivo Mobile",
            "price": 5000,
            "quantity": 10,
            "category": "Electronics"
        }
    )

    response = client.get("/products?category=Electronics")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "Mobile"



def test_sort_products_by_price_ascending(client):
    client.post("/products", json={
        "name": "Laptop",
        "price": 55000,
        "quantity": 5,
        "category": "Electronics"
    })

    client.post("/products", json={
        "name": "Mouse",
        "price": 500,
        "quantity": 10,
        "category": "Accessories"
    })

    response = client.get("/products?sort_by=price&order=asc")

    assert response.status_code == 200

    products = response.json()

    assert products[0]["price"] == 500
    assert products[1]["price"] == 55000


def test_sort_products_by_price_descending(client):
    client.post("/products", json={
        "name": "Laptop",
        "price": 55000,
        "quantity": 5,
        "category": "Electronics"
    })

    client.post("/products", json={
        "name": "Mouse",
        "price": 500,
        "quantity": 10,
        "category": "Accessories"
    })

    response = client.get("/products?sort_by=price&order=desc")

    assert response.status_code == 200

    products = response.json()

    assert products[0]["price"] == 55000
    assert products[1]["price"] == 500


def test_invalid_sort_field(client):
    response = client.get("/products?sort_by=invalid")

    assert response.status_code == 400
    assert response.json()["detail"] == "Invalid sort field"



def test_check_product_stock(client):
    create_response = client.post("/products", json={
        "name": "Mobile",
        "description": "Vivo Mobile",
        "price": 15000,
        "quantity": 10,
        "category": "Electronics"
    })

    product_id = create_response.json()["id"]

    response = client.get(f"/products/{product_id}/stock")

    assert response.status_code == 200
    assert response.json()["available_quantity"] == 10



def test_increase_product_stock(client):
    create_response = client.post("/products", json={
        "name": "Laptop",
        "price": 50000,
        "quantity": 10,
        "category": "Electronics"
    })

    product_id = create_response.json()["id"]

    response = client.patch(
        f"/products/{product_id}/stock/increase",
        json={"quantity": 5}
    )

    assert response.status_code == 200
    assert response.json()["available_quantity"] == 15



def test_decrease_product_stock(client):
    create_response = client.post("/products", json={
        "name": "Mouse",
        "price": 500,
        "quantity": 10,
        "category": "Accessories"
    })

    product_id = create_response.json()["id"]

    response = client.patch(
        f"/products/{product_id}/stock/decrease",
        json={"quantity": 3}
    )

    assert response.status_code == 200
    assert response.json()["available_quantity"] == 7



def test_decrease_stock_insufficient_quantity(client):
    create_response = client.post("/products", json={
        "name": "Keyboard",
        "price": 1500,
        "quantity": 5,
        "category": "Accessories"
    })

    product_id = create_response.json()["id"]

    response = client.patch(
        f"/products/{product_id}/stock/decrease",
        json={"quantity": 10}
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Insufficient stock available"


def test_create_product_with_brand(client):
    response = client.post(
        "/products",
        json={
            "name": "Laptop",
            "description": "Dell business laptop",
            "price": 65000,
            "quantity": 15,
            "category": "Electronics",
            "brand": "Dell"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == "Laptop"
    assert data["brand"] == "Dell"


def test_create_product_without_brand(client):
    response = client.post(
        "/products",
        json={
            "name": "Keyboard",
            "description": "Wireless keyboard",
            "price": 1500,
            "quantity": 25,
            "category": "Accessories"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == "Keyboard"
    assert data["brand"] is None

def test_update_product_brand(client):
    create_response = client.post(
        "/products",
        json={
            "name": "Laptop",
            "description": "Business laptop",
            "price": 65000,
            "quantity": 10,
            "category": "Electronics",
            "brand": "Dell"
        }
    )

    product_id = create_response.json()["id"]

    update_response = client.put(
        f"/products/{product_id}",
        json={
            "name": "Laptop",
            "description": "Updated business laptop",
            "price": 70000,
            "quantity": 15,
            "category": "Electronics",
            "brand": "HP"
        }
    )

    assert update_response.status_code == 200
    assert update_response.json()["brand"] == "HP"
    assert update_response.json()["price"] == 70000



def test_create_product_with_invalid_data(client):
    response = client.post(
        "/products",
        json={
            "name": "A",
            "description": "Invalid product",
            "price": -100,
            "quantity": -5,
            "category": "Electronics",
            "brand": "Dell"
        }
    )

    assert response.status_code == 422


def test_create_product_with_zero_quantity(client):
    response = client.post(
        "/products/",
        json={
            "name": "Mouse",
            "description": "Wireless mouse",
            "price": 500,
            "quantity": 0,
            "category": "Electronics"
        }
    )

    assert response.status_code == 400
    assert response.json()["quantity"] == 0