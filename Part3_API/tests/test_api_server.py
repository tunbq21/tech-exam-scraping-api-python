import pytest
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi.testclient import TestClient
from api_server import app, books_inventory_database

client = TestClient(app)

@pytest.fixture(autouse=True)
def clear_db():
    books_inventory_database.clear()

def test_get_books_empty():
    response = client.get("/books")
    assert response.status_code == 200
    assert response.json() == []

def test_add_book_unauthorized():
    book_data = {
        "title": "Test Book",
        "price": "£10.00",
        "availability": "In stock",
        "product_page_link": "http://example.com",
        "star_rating": 5,
        "publisher_country": "USA"
    }
    response = client.post("/books", json=book_data)
    assert response.status_code == 401

def test_add_book_authorized():
    book_data = {
        "title": "Authorized Book",
        "price": "£10.00",
        "availability": "In stock",
        "product_page_link": "http://example.com",
        "star_rating": 4,
        "publisher_country": "UK"
    }
    response = client.post("/books", json=book_data, headers={"X-API-Key": "secret-token-123"})
    assert response.status_code == 201
    assert response.json()["title"] == "Authorized Book"

def test_get_books_with_data():
    book_data = {
        "title": "Another Book",
        "price": "£10.00",
        "availability": "In stock",
        "product_page_link": "http://example.com",
        "star_rating": 3,
        "publisher_country": "France"
    }
    client.post("/books", json=book_data, headers={"X-API-Key": "secret-token-123"})
    response = client.get("/books")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["title"] == "Another Book"

def test_delete_book():
    book_data = {
        "title": "Book to Delete",
        "price": "£10.00",
        "availability": "In stock",
        "product_page_link": "http://example.com",
        "star_rating": 1,
        "publisher_country": "Germany"
    }
    client.post("/books", json=book_data, headers={"X-API-Key": "secret-token-123"})
    del_response = client.delete("/books/Book to Delete")
    assert del_response.status_code == 401
    del_response = client.delete("/books/Book to Delete", headers={"X-API-Key": "secret-token-123"})
    assert del_response.status_code == 200
    get_response = client.get("/books")
    assert len(get_response.json()) == 0
