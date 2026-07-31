import sys
import os

# Add the project root to Python's path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to Smart Expense Tracker API"
    }


def test_get_expenses():
    response = client.get("/expenses")
    assert response.status_code == 200


def test_total():
    response = client.get("/expenses/total")
    assert response.status_code == 200


def test_filter_expenses():
    response = client.get("/expenses?category=Food")
    assert response.status_code == 200


def test_delete_invalid():
    response = client.delete("/expenses/9999")
    assert response.status_code == 404