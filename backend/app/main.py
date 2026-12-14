from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from app.domain.calendar import WorldDate
from app.domain.character_engine import (
    ActionType,
    CharacterState,
    SocialOrigin,
    create_character,
    perform_action,
)
from app.domain.character_repository import CharacterRepository

character_repository = CharacterRepository()

app = FastAPI(
    title="A Sociedade dos Bons Costumes API",
    version="0.3.0",
    description="Motor determinístico inicial do mundo de Ashbourne.",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


class AdvanceWorldClockRequest(BaseModel):
    year: int = Field(ge=1, le=9999)
    month: int = Field(ge=1, le=12)
    day: int = Field(ge=1, le=31)
    hour: int = Field(ge=0, le=23)
    minute: int = Field(ge=0, le=59)
    minutes: int = Field(gt=0, le=10080, description="Minutos ficcionais a avançar; máximo de sete dias.")


class CreateCharacterRequest(BaseModel):
    name: str = Field(min_length=1, max_length=80)
    origin: SocialOrigin
    profession: str | None = Field(default=None, max_length=60)


class DateSnapshot(BaseModel):
    year: int
    month: int
    day: int
    hour: int
    minute: int


class CharacterSnapshot(BaseModel):
    id: str
    name: str
    origin: SocialOrigin
    profession: str | None = None
    money_pence: int = Field(ge=0)
    date: DateSnapshot
    energy: int = Field(ge=0, le=100)
    reputation: int
    skills: dict[str, int] = Field(default_factory=dict)
    met_npcs: list[str] = Field(default_factory=list)
    journal: list[str] = Field(default_factory=list)

    def to_domain(self) -> CharacterState:
        return CharacterState(
            id=self.id,
            name=self.name,
            origin=self.origin,
            profession=self.profession,
            money_pence=self.money_pence,
            date=WorldDate(**self.date.model_dump()),
            energy=self.energy,
            reputation=self.reputation,
            skills=self.skills,
            met_npcs=self.met_npcs,
            journal=self.journal,
        )


class CharacterActionRequest(BaseModel):
    action: ActionType
    target_id: str | None = None
    distance_m: float | None = Field(default=None, ge=0, le=1000)


@app.get("/health", tags=["system"])
def health() -> dict[str, str]:
    return {"status": "ok", "service": "ashbourne-api"}


@app.get("/", tags=["system"])
def root() -> dict[str, str]:
    return {
        "name": "A Sociedade dos Bons Costumes",
        "stage": "playable-prototype",
        "docs": "/docs",
    }


@app.get("/world/calendar", tags=["world"])
def world_calendar() -> dict[str, int | str]:
    return WorldDate().to_dict()


@app.post("/world/calendar/advance", tags=["world"])
def advance_world_calendar(request: AdvanceWorldClockRequest) -> dict[str, int | str]:
    try:
        current = WorldDate(
            year=request.year,
            month=request.month,
            day=request.day,
            hour=request.hour,
            minute=request.minute,
        )
        return current.advance(request.minutes).to_dict()
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error


@app.post("/characters", tags=["characters"])
def new_character(request: CreateCharacterRequest) -> dict:
    try:
        character = create_character(request.name, request.origin, request.profession)
        character_repository.save(character)
        return character.to_dict()
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error


@app.get("/characters/{character_id}", tags=["characters"])
def get_character(character_id: str) -> dict:
    saved = character_repository.get(character_id)
    if saved is None:
        raise HTTPException(status_code=404, detail="Personagem não encontrada.")
    return saved


@app.post("/characters/{character_id}/actions", tags=["characters"])
def apply_character_action(
    character_id: str, request: CharacterActionRequest
) -> dict:
    saved = character_repository.get(character_id)
    if saved is None:
        raise HTTPException(status_code=404, detail="Personagem não encontrada.")
    character = CharacterSnapshot.model_validate(saved).to_domain()
    result = perform_action(
        character,
        request.action,
        target_id=request.target_id,
        distance_m=request.distance_m,
    )
    if not result.accepted or result.character is None:
        raise HTTPException(status_code=422, detail=result.message)
    character_repository.save(result.character)
    return {"accepted": True, "message": result.message, "character": result.character.to_dict()}
