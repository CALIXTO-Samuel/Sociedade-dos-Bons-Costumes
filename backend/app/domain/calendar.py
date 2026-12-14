"""Calendário ficcional determinístico de Ashbourne."""

from dataclasses import asdict, dataclass


MONTH_LENGTHS = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
MONTH_NAMES = (
    "janeiro", "fevereiro", "março", "abril", "maio", "junho",
    "julho", "agosto", "setembro", "outubro", "novembro", "dezembro",
)


def is_leap_year(year: int) -> bool:
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def days_in_month(year: int, month: int) -> int:
    if not 1 <= month <= 12:
        raise ValueError("Mês deve estar entre 1 e 12.")
    if month == 2 and is_leap_year(year):
        return 29
    return MONTH_LENGTHS[month - 1]


@dataclass(frozen=True)
class WorldDate:
    year: int = 1888
    month: int = 5
    day: int = 1
    hour: int = 9
    minute: int = 0

    def __post_init__(self) -> None:
        if self.year < 1:
            raise ValueError("Ano inválido.")
        if not 1 <= self.month <= 12:
            raise ValueError("Mês deve estar entre 1 e 12.")
        if not 1 <= self.day <= days_in_month(self.year, self.month):
            raise ValueError("Dia inválido para o mês informado.")
        if not 0 <= self.hour <= 23:
            raise ValueError("Hora deve estar entre 0 e 23.")
        if not 0 <= self.minute <= 59:
            raise ValueError("Minuto deve estar entre 0 e 59.")

    def advance(self, minutes: int) -> "WorldDate":
        if isinstance(minutes, bool) or not isinstance(minutes, int) or minutes < 0:
            raise ValueError("O avanço deve ser um número inteiro não negativo.")
        total = self.hour * 60 + self.minute + minutes
        day_offset, minute_of_day = divmod(total, 1440)
        year, month, day = self.year, self.month, self.day
        while day_offset:
            remaining = days_in_month(year, month) - day
            if day_offset <= remaining:
                day += day_offset
                day_offset = 0
            else:
                day_offset -= remaining + 1
                day = 1
                if month == 12:
                    month = 1
                    year += 1
                else:
                    month += 1
        hour, minute = divmod(minute_of_day, 60)
        return WorldDate(year, month, day, hour, minute)

    def to_dict(self) -> dict[str, int | str]:
        return {**asdict(self), "month_name": MONTH_NAMES[self.month - 1]}
