import pytest
from fastapi.testclient import TestClient

from app import main as main_module
from app.main import app
from app.domain.character_repository import CharacterRepository

client = TestClient(app)


@pytest.fixture(autouse=True)
def isolated_character_database(monkeypatch):
    repository = CharacterRepository(":memory:")
    monkeypatch.setattr(main_module, "character_repository", repository)
    yield
    repository.close()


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


def test_character_creation_endpoint_returns_deterministic_origin_data() -> None:
    response = client.post(
        "/characters",
        json={"name": "Ada Reed", "origin": "very_poor", "profession": None},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Ada Reed"
    assert data["origin"] == "very_poor"
    assert data["money_pence"] == 24
    assert data["date"]["year"] == 1888


def test_character_action_endpoint_validates_conversation_distance() -> None:
    created = client.post(
        "/characters",
        json={"name": "Ada Reed", "origin": "worker"},
    ).json()
    payload = {
        "character": {
            "id": created["id"],
            "name": created["name"],
            "origin": created["origin"],
            "profession": created["profession"],
            "money_pence": created["money_pence"],
            "date": {"year": 1888, "month": 5, "day": 1, "hour": 9, "minute": 0},
            "energy": 100,
            "reputation": 0,
            "skills": {},
            "met_npcs": [],
            "journal": created["journal"],
        },
        "action": "talk",
        "target_id": "margaret",
        "distance_m": 2.0,
    }
    response = client.post(f"/characters/{created['id']}/actions", json=payload)
    assert response.status_code == 200
    assert response.json()["character"]["date"]["minute"] == 10
    assert response.json()["character"]["met_npcs"] == ["margaret"]


def test_character_action_endpoint_rejects_unknown_npc() -> None:
    created = client.post(
        "/characters",
        json={"name": "Ada Reed", "origin": "worker"},
    ).json()
    payload = {
        "character": {
            "id": created["id"], "name": created["name"], "origin": created["origin"],
            "profession": None, "money_pence": created["money_pence"],
            "date": {"year": 1888, "month": 5, "day": 1, "hour": 9, "minute": 0},
            "energy": 100, "reputation": 0, "skills": {}, "met_npcs": [], "journal": [],
        },
        "action": "talk", "target_id": "invented-person", "distance_m": 1.0,
    }
    response = client.post(f"/characters/{created['id']}/actions", json=payload)
    assert response.status_code == 422


def test_character_action_endpoint_rejects_unknown_character_id() -> None:
    created = client.post(
        "/characters",
        json={"name": "Ada Reed", "origin": "worker"},
    ).json()
    payload = {
        "character": {
            "id": created["id"], "name": created["name"], "origin": created["origin"],
            "profession": None, "money_pence": created["money_pence"],
            "date": {"year": 1888, "month": 5, "day": 1, "hour": 9, "minute": 0},
            "energy": 100, "reputation": 0, "skills": {}, "met_npcs": [], "journal": [],
        },
        "action": "rest",
    }
    response = client.post("/characters/not-the-same-id/actions", json=payload)
    assert response.status_code == 409
