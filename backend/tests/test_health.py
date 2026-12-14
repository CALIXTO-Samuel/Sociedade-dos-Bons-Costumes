from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_endpoint() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "ashbourne-api"}



def test_world_calendar_starts_in_may_1888() -> None:
    response = client.get("/world/calendar")
    assert response.status_code == 200
    assert response.json()["year"] == 1888
    assert response.json()["month_name"] == "maio"


def test_world_calendar_advance_is_deterministic() -> None:
    response = client.post(
        "/world/calendar/advance",
        json={"year": 1888, "month": 12, "day": 31, "hour": 23, "minute": 30, "minutes": 60},
    )
    assert response.status_code == 200
    assert response.json()["year"] == 1889
    assert response.json()["month"] == 1
    assert response.json()["day"] == 1
    assert response.json()["hour"] == 0
    assert response.json()["minute"] == 30


def test_world_calendar_rejects_invalid_dates() -> None:
    response = client.post(
        "/world/calendar/advance",
        json={"year": 1888, "month": 2, "day": 30, "hour": 10, "minute": 0, "minutes": 30},
    )
    assert response.status_code == 422
