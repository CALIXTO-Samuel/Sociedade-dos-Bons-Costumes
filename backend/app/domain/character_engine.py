"""Regras determinísticas iniciais para personagens de Ashbourne.

Este módulo não depende de IA nem de infraestrutura externa. Valores de partida
são parâmetros de protótipo e devem ser balanceados antes do lançamento.
"""

from dataclasses import asdict, dataclass, field
from enum import Enum
from uuid import uuid4

from app.domain.calendar import WorldDate


class SocialOrigin(str, Enum):
    VERY_POOR = "very_poor"
    WORKER = "worker"
    STABLE_WORKER = "stable_worker"


class ActionType(str, Enum):
    TALK = "talk"
    REST = "rest"


STARTING_FUNDS_PENCE: dict[SocialOrigin, int] = {
    SocialOrigin.VERY_POOR: 24,       # 2 shillings
    SocialOrigin.WORKER: 120,         # 10 shillings
    SocialOrigin.STABLE_WORKER: 240,  # 1 pound
}

KNOWN_NPCS = {
    "margaret": "Margaret Whitmore",
    "thomas": "Thomas Reed",
    "eliza": "Eliza Moore",
    "arthur": "Arthur Bell",
}


@dataclass
class CharacterState:
    id: str
    name: str
    origin: SocialOrigin
    profession: str | None
    money_pence: int
    date: WorldDate = field(default_factory=WorldDate)
    energy: int = 100
    reputation: int = 0
    skills: dict[str, int] = field(default_factory=dict)
    met_npcs: list[str] = field(default_factory=list)
    journal: list[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "origin": self.origin.value,
            "profession": self.profession,
            "money_pence": self.money_pence,
            "money_display": format_old_currency(self.money_pence),
            "date": self.date.to_dict(),
            "energy": self.energy,
            "reputation": self.reputation,
            "skills": dict(self.skills),
            "met_npcs": list(self.met_npcs),
            "journal": list(self.journal[-30:]),
        }


@dataclass(frozen=True)
class ActionResult:
    accepted: bool
    message: str
    character: CharacterState | None


def format_old_currency(pence: int) -> str:
    """Formata libras, xelins e pence no sistema britânico pré-decimal."""
    pounds, remainder = divmod(pence, 240)
    shillings, pennies = divmod(remainder, 12)
    return f"£{pounds} {shillings}s {pennies}d"


def create_character(name: str, origin: SocialOrigin, profession: str | None = None) -> CharacterState:
    clean_name = " ".join(name.split())
    if not clean_name or len(clean_name) > 28:
        raise ValueError("O nome deve ter entre 1 e 28 caracteres.")
    if profession is not None:
        profession = " ".join(profession.split())
        if not profession or len(profession) > 60:
            raise ValueError("Profissão inválida.")
    return CharacterState(
        id=str(uuid4()),
        name=clean_name,
        origin=origin,
        profession=profession,
        money_pence=STARTING_FUNDS_PENCE[origin],
        journal=["Chegada à praça central de Ashbourne, em maio de 1888."],
    )


def perform_action(
    character: CharacterState,
    action: ActionType,
    target_id: str | None = None,
    distance_m: float | None = None,
) -> ActionResult:
    if action == ActionType.TALK:
        if target_id not in KNOWN_NPCS:
            return ActionResult(False, "Esta pessoa não está registrada no mundo atual.", None)
        if distance_m is None or distance_m < 0 or distance_m > 3.8:
            return ActionResult(False, "É necessário estar próximo da pessoa para conversar.", None)
        character.date = character.date.advance(10)
        if target_id not in character.met_npcs:
            character.met_npcs.append(target_id)
        character.journal.append(f"Conversou com {KNOWN_NPCS[target_id]} na praça.")
        character.journal = character.journal[-30:]
        return ActionResult(True, "Conversa registrada; dez minutos se passaram.", character)

    if action == ActionType.REST:
        character.date = character.date.advance(60)
        character.energy = min(100, character.energy + 25)
        character.journal.append("Descansou por uma hora na praça.")
        character.journal = character.journal[-30:]
        return ActionResult(True, "Uma hora se passou; energia recuperada.", character)

    return ActionResult(False, "Ação não reconhecida.", None)
