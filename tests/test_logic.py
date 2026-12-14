"""Tests for calculate() against known (start date, business days, end date) cases.

Run with: uv run pytest -v
Needs internet access, since calculate() queries the holidays API.
"""
from datetime import date

import pytest

from exceptions import  StartDateIsHolidayError
from functions import  calculate

PROVINCE = "Córdoba"

# (start date, business days, expected end date)
CASES = [
    (date(2026, 1, 5), 10, date(2026, 1, 19)),
    (date(2026, 2, 12), 5, date(2026, 2, 23)),
    (date(2026, 3, 20), 4, date(2026, 3, 30)),
    (date(2026, 3, 31), 5, date(2026, 4, 9)),
    (date(2026, 4, 30), 3, date(2026, 5, 6)),
    (date(2026, 5, 22), 5, date(2026, 6, 1)),
    (date(2026, 6, 12), 5, date(2026, 6, 22)),
    (date(2026, 7, 8), 10, date(2026, 7, 24)),
    (date(2026, 11, 19), 5, date(2026, 11, 27)),
    (date(2026, 12, 4), 5, date(2026, 12, 15)),
]


@pytest.mark.parametrize(
    "start_date, business_days, expected",
    CASES,
    ids=[f"{start:%d/%m/%Y}+{days}" for start, days, _ in CASES],
)
def test_cordoba(start_date, business_days, expected):
    assert calculate(start_date, business_days, PROVINCE) == expected

# National holidays and non-working days of 2026: starting on any of them must raise.
NATIONAL_HOLIDAYS = [
    date(2026, 1, 1),
    date(2026, 2, 16),
    date(2026, 2, 17),
    date(2026, 3, 23),
    date(2026, 3, 24),
    date(2026, 4, 2),
    date(2026, 4, 3),
    date(2026, 5, 1),
    date(2026, 5, 25),
    date(2026, 6, 15),
    date(2026, 6, 20),
    date(2026, 7, 9),
    date(2026, 7, 10),
    date(2026, 8, 17),
    date(2026, 10, 12),
    date(2026, 11, 23),
    date(2026, 12, 7),
    date(2026, 12, 8),
    date(2026, 12, 25),
]


@pytest.mark.parametrize(
    "start_date",
    NATIONAL_HOLIDAYS,
    ids=[f"{day:%d/%m/%Y}" for day in NATIONAL_HOLIDAYS],
)
def test_national_holiday_raises(start_date):
    with pytest.raises(StartDateIsHolidayError):
        calculate(start_date, 5, PROVINCE)


# Weekends: a procedure cannot start on a Saturday or a Sunday.
WEEKENDS = [
    date(2026, 12, 5),  # Saturday
    date(2026, 12, 6),  # Sunday
]


@pytest.mark.parametrize(
    "start_date",
    WEEKENDS,
    ids=[f"{day:%d/%m/%Y}" for day in WEEKENDS],
)
def test_weekend_raises(start_date):
    with pytest.raises(StartDateIsHolidayError):
        calculate(start_date, 5, PROVINCE)


# (province, provincial holiday of 2026)
PROVINCIAL_HOLIDAYS = [
    ("Córdoba", date(2026, 11, 10)),
    ("La Rioja", date(2026, 3, 1)),
    ("La Rioja", date(2026, 5, 20)),
    ("La Rioja", date(2026, 12, 31)),
    ("Catamarca", date(2026, 5, 11)),
    ("Catamarca", date(2026, 8, 25)),
    ("Catamarca", date(2026, 9, 7)),
    ("Salta", date(2026, 2, 20)),
    ("Jujuy", date(2026, 8, 23)),
    ("Tucumán", date(2026, 9, 24)),
    ("Santiago del Estero", date(2026, 7, 25)),
    ("San Luis", date(2026, 5, 3)),
    ("Mendoza", date(2026, 7, 25)),
    ("San Juan", date(2026, 6, 27)),
    ("Chubut", date(2026, 4, 30)),
    ("Chubut", date(2026, 7, 28)),
    ("Chubut", date(2026, 12, 13)),
    ("Tierra del Fuego", date(2026, 6, 1)),
    ("Rio Negro", date(2026, 6, 28)),
    ("Santa Cruz", date(2026, 10, 27)),
    ("Entre Ríos", date(2026, 2, 3)),
]


@pytest.mark.parametrize(
    "province, start_date",
    PROVINCIAL_HOLIDAYS,
    ids=[f"{province}-{day:%d/%m/%Y}" for province, day in PROVINCIAL_HOLIDAYS],
)
def test_provincial_holiday_raises(province, start_date):
    with pytest.raises(StartDateIsHolidayError):
        calculate(start_date, 5, province)
