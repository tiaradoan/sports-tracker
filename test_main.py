from fastapi.testclient import TestClient
from main import app

client = TestClient(app)
def test_negative_steps_rejected():
    bad_walk = {"sport": "walking", "name": "Bad walk", "steps": -5000,
                "distance_km": 1.0, "duration_mins": 10, "calories_burned": 50,
                "date": "2026-12-31", "user_id": 1}
    response = client.post("/workouts", json=bad_walk)
    assert response.status_code == 422