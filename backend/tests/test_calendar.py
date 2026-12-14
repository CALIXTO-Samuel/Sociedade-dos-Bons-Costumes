import pytest

from app.domain.calendar import WorldDate, days_in_month, is_leap_year


def test_world_starts_in_ashbourne_1888() -> None:
    assert WorldDate() == WorldDate(1888, 5, 1, 9, 0)


def test_advance_crosses_midnight() -> None:
    assert WorldDate(1888, 5, 1, 23, 30).advance(90) == WorldDate(1888, 5, 2, 1, 0)


def test_advance_crosses_month_and_year() -> None:
    assert WorldDate(1888, 12, 31, 23, 30).advance(60) == WorldDate(1889, 1, 1, 0, 30)


def test_gregorian_leap_year_rules() -> None:
    assert is_leap_year(1888)
    assert not is_leap_year(1900)
    assert is_leap_year(2000)
    assert days_in_month(1888, 2) == 29


def test_invalid_date_and_negative_advance_are_rejected() -> None:
    with pytest.raises(ValueError):
        WorldDate(1888, 2, 30)
    with pytest.raises(ValueError):
        WorldDate().advance(-1)
