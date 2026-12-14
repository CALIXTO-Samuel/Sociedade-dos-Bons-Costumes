from app.domain.character_engine import ActionType, SocialOrigin, create_character, perform_action
from app.domain.character_repository import CharacterRepository


def test_repository_persists_and_reloads_character() -> None:
    repository = CharacterRepository(":memory:")
    character = create_character("Ada Reed", SocialOrigin.WORKER)
    repository.save(character)
    loaded = repository.get(character.id)
    assert loaded is not None
    assert loaded["name"] == "Ada Reed"
    assert loaded["money_pence"] == character.money_pence
    repository.close()


def test_repository_saves_only_validated_updated_state() -> None:
    repository = CharacterRepository(":memory:")
    character = create_character("Ada Reed", SocialOrigin.WORKER)
    repository.save(character)
    result = perform_action(character, ActionType.REST)
    assert result.accepted
    repository.save(character)
    loaded = repository.get(character.id)
    assert loaded is not None
    assert loaded["date"]["hour"] == 10
    repository.close()
