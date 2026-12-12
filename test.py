"""Tests for calculate() against known (start date, business days, end date) cases.

Run with: uv run pytest test.py -v
Needs internet access, since calculate() queries the holidays API.
"""
from datetime import date

import pytest

from main import calculate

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
