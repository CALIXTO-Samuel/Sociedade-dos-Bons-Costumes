from app.domain.professions import (
    CareerStartMode,
    CharacterCareerProfile,
    assess_career_change,
    assess_profession,
)


def test_character_can_start_without_profession() -> None:
    assert CareerStartMode.START_WITHOUT_PROFESSION.value == "start_without_profession"


def test_profession_requires_its_skills() -> None:
    result = assess_profession(CharacterCareerProfile(), "journalist")
    assert result.eligible is False
    assert len(result.reasons) == 2


def test_carpenter_requires_apprenticeship_and_skill() -> None:
    profile = CharacterCareerProfile(skills={"woodworking": 1})
    result = assess_profession(profile, "carpenter")
    assert result.eligible is False
    assert "aprendizagem" in result.reasons[0]


def test_eligible_profession_is_not_automatically_assigned() -> None:
    profile = CharacterCareerProfile(
        skills={"woodworking": 1},
        completed_apprenticeships=frozenset({"carpenter"}),
    )
    result = assess_profession(profile, "carpenter")
    assert result.eligible is True
    assert profile.current_professions == frozenset()


def test_career_change_rejects_duplicate_current_profession() -> None:
    profile = CharacterCareerProfile(current_professions=frozenset({"merchant"}))
    result = assess_career_change(profile, "merchant")
    assert result.eligible is False
