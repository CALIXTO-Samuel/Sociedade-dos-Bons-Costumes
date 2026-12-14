from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.domain.calendar import WorldDate

app = FastAPI(
    title="A Sociedade dos Bons Costumes API",
    version="0.2.0",
    description="API inicial do mundo de Ashbourne.",
)


class AdvanceWorldClockRequest(BaseModel):
    year: int = Field(ge=1, le=9999)
    month: int = Field(ge=1, le=12)
    day: int = Field(ge=1, le=31)
    hour: int = Field(ge=0, le=23)
    minute: int = Field(ge=0, le=59)
    minutes: int = Field(gt=0, le=10080, description="Minutos ficcionais a avançar; máximo de sete dias.")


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
    """Retorna o início canônico do calendário de Ashbourne."""
    return WorldDate().to_dict()


@app.post("/world/calendar/advance", tags=["world"])
def advance_world_calendar(request: AdvanceWorldClockRequest) -> dict[str, int | str]:
    """Calcula a passagem do tempo sem consultar o relógio real."""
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
