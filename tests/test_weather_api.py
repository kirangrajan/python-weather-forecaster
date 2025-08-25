import pytest
from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)

def test_forecast():
    response = client.get("/getforecastByCity?city=London")
    assert response.status_code == 200
    data = response.json()
    assert data["city"] == "London"
    assert "temperature_c" in data
    assert "temperature_f" in data
    assert "description" in data
