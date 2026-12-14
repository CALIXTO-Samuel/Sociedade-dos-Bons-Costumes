import pytest

from app.domain.character_engine import (
    ActionType,
    SocialOrigin,
    create_character,
    format_old_currency,
    perform_action,
)


def test_creation_uses_origin_for_provisional_starting_funds() -> None:
    poor = create_character("  Ada   Reed ", SocialOrigin.VERY_POOR)
    worker = create_character("Thomas", SocialOrigin.WORKER)
    stable = create_character("Margaret", SocialOrigin.STABLE_WORKER)
    assert poor.name == "Ada Reed"
    assert poor.money_pence < worker.money_pence < stable.money_pence
    assert poor.date.year == 1888
    assert poor.energy == 100


def test_currency_uses_pre_decimal_pounds_shillings_and_pence() -> None:
    assert format_old_currency(253) == "£1 1s 1d"


def test_talk_requires_known_npc_and_proximity() -> None:
    character = create_character("Ada", SocialOrigin.WORKER)
    rejected = perform_action(character, ActionType.TALK, "margaret", 5.0)
    assert not rejected.accepted
    assert character.date.minute == 0
    accepted = perform_action(character, ActionType.TALK, "margaret", 2.0)
    assert accepted.accepted
    assert character.date.minute == 10
    assert character.met_npcs == ["margaret"]


def test_talk_rejects_unknown_person() -> None:
    character = create_character("Ada", SocialOrigin.WORKER)
    result = perform_action(character, ActionType.TALK, "unknown", 1.0)
    assert not result.accepted
    assert character.date.minute == 0


def test_rest_advances_time_and_recovers_energy() -> None:
    character = create_character("Ada", SocialOrigin.WORKER)
    character.energy = 60
    result = perform_action(character, ActionType.REST)
    assert result.accepted
    assert character.energy == 85
    assert character.date.hour == 10


def test_rest_does_not_overfill_energy() -> None:
    character = create_character("Ada", SocialOrigin.WORKER)
    character.energy = 95
    perform_action(character, ActionType.REST)
    assert character.energy == 100


def test_invalid_character_name_is_rejected() -> None:
    with pytest.raises(ValueError):
        create_character("   ", SocialOrigin.WORKER)
