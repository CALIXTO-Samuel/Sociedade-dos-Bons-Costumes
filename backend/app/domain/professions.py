"""Catálogo e validação inicial de oportunidades profissionais.

Os valores deste módulo são dados de protótipo, não uma economia final.
A camada de IA pode sugerir uma intenção; este módulo valida requisitos.
"""

from dataclasses import dataclass, field
from enum import Enum


class CareerStartMode(str, Enum):
    CHOOSE_PROFESSION = "choose_profession"
    START_WITHOUT_PROFESSION = "start_without_profession"


@dataclass(frozen=True)
class Profession:
    id: str
    name: str
    description: str
    required_skills: dict[str, int] = field(default_factory=dict)
    requires_apprenticeship: bool = False


@dataclass(frozen=True)
class CharacterCareerProfile:
    skills: dict[str, int] = field(default_factory=dict)
    completed_apprenticeships: frozenset[str] = frozenset()
    current_professions: frozenset[str] = frozenset()


@dataclass(frozen=True)
class CareerAssessment:
    profession_id: str
    eligible: bool
    reasons: tuple[str, ...]


PROFESSIONS: tuple[Profession, ...] = (
    Profession(
        id="carpenter",
        name="Carpinteiro",
        description="Trabalha com madeira, ferramentas e construção de móveis.",
        required_skills={"woodworking": 1},
        requires_apprenticeship=True,
    ),
    Profession(
        id="merchant",
        name="Comerciante",
        description="Administra vendas, estoque, fornecedores e atendimento.",
        required_skills={"commerce": 1},
    ),
    Profession(
        id="cook",
        name="Cozinheiro",
        description="Prepara refeições e organiza o trabalho de uma cozinha.",
        required_skills={"cooking": 1},
    ),
    Profession(
        id="journalist",
        name="Jornalista",
        description="Investiga acontecimentos e prepara textos para publicação.",
        required_skills={"writing": 2, "observation": 1},
    ),
    Profession(
        id="teacher",
        name="Professor",
        description="Ensina conhecimentos e acompanha o desenvolvimento de alunos.",
        required_skills={"knowledge": 2, "communication": 1},
    ),
)


def get_profession(profession_id: str) -> Profession | None:
    return next((item for item in PROFESSIONS if item.id == profession_id), None)


def assess_profession(
    profile: CharacterCareerProfile, profession_id: str
) -> CareerAssessment:
    profession = get_profession(profession_id)
    if profession is None:
        return CareerAssessment(
            profession_id=profession_id,
            eligible=False,
            reasons=("Profissão inexistente no catálogo.",),
        )

    reasons: list[str] = []
    for skill, required_level in profession.required_skills.items():
        current_level = profile.skills.get(skill, 0)
        if current_level < required_level:
            reasons.append(
                f"Competência '{skill}' exige nível {required_level}; nível atual: {current_level}."
            )

    if (
        profession.requires_apprenticeship
        and profession_id not in profile.completed_apprenticeships
    ):
        reasons.append("É necessário concluir um período de aprendizagem.")

    return CareerAssessment(
        profession_id=profession_id,
        eligible=not reasons,
        reasons=tuple(reasons),
    )


def assess_career_change(
    profile: CharacterCareerProfile, profession_id: str
) -> CareerAssessment:
    """Valida requisitos sem alterar a carreira atual da personagem."""
    if profession_id in profile.current_professions:
        return CareerAssessment(
            profession_id=profession_id,
            eligible=False,
            reasons=("A personagem já exerce esta profissão.",),
        )
    return assess_profession(profile, profession_id)
