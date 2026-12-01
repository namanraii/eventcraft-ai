"""Indian digit grouping used in every rupee figure the planner writes."""

from __future__ import annotations

import pytest

from src.core.money import format_inr, group_digits


@pytest.mark.parametrize(
    ("amount", "expected"),
    [
        (0, "0"),
        (7, "7"),
        (999, "999"),
        (1_000, "1,000"),
        (99_999, "99,999"),
        (1_00_000, "1,00,000"),
        (12_34_567, "12,34,567"),
        (1_80_00_000, "1,80,00,000"),
        (12_34_56_78_901, "12,34,56,78,901"),
    ],
)
def test_group_digits_uses_lakh_and_crore_grouping(amount: int, expected: str) -> None:
    assert group_digits(amount) == expected


def test_group_digits_drops_the_sign() -> None:
    assert group_digits(-18_00_000) == "18,00,000"


@pytest.mark.parametrize(
    ("amount", "expected"),
    [
        (0, "0"),
        (-5, "-5"),
        (-1_000, "-1,000"),
        (-18_00_000, "-18,00,000"),
        (25_00_000, "25,00,000"),
    ],
)
def test_format_inr_keeps_a_leading_minus(amount: int, expected: str) -> None:
    assert format_inr(amount) == expected
