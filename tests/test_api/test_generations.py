from fastapi.testclient import TestClient
from src.main import app
from src.schemas.generation import GenerationCreate, GenerationResponse
from src.models.generation import Generation
from sqlalchemy.orm import Session
from src.database import get_db

def override_get_db():
    db = next(get_db())
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)

def test_create_generation():
    response = client.post(
        "/api/v1/generations/",
        json={"prompt": "A beautiful sunset", "parameters": {"width": 512, "height": 512}}
    )
    assert response.status_code == 201
    data = response.json()
    assert "id" in data
    assert data["prompt"] == "A beautiful sunset"

def test_get_generation():
    # Assuming a generation with ID 1 exists
    response = client.get("/api/v1/generations/1")
    assert response.status_code == 200
    data = response.json()
    assert "id" in data
    assert data["id"] == 1

def test_get_nonexistent_generation():
    response = client.get("/api/v1/generations/999")
    assert response.status_code == 404

def test_create_generation_invalid_data():
    response = client.post(
        "/api/v1/generations/",
        json={"prompt": "", "parameters": {"width": 512, "height": 512}}
    )
    assert response.status_code == 422

def test_generation_status():
    # Assuming a generation with ID 1 exists
    response = client.get("/api/v1/generations/1/status")
    assert response.status_code == 200
    data = response.json()
    assert "status" in data
    assert data["status"] in ["pending", "completed", "failed"]  # Example statuses