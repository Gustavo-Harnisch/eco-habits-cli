from datetime import date

from eco_habits.models import Habit
from eco_habits.services import build_summary


def test_build_summary() -> None:
    habits = [
        Habit("Recycle", 2, date(2026, 7, 20)),
        Habit("Ride a bicycle", 5, date(2026, 7, 21)),
        Habit("Recycle", 2, date(2026, 7, 22)),
    ]

    summary = build_summary(habits)

    assert summary.total_entries == 3
    assert summary.total_points == 9
    assert summary.most_common_habit == "Recycle"


def test_build_empty_summary() -> None:
    summary = build_summary([])
    assert summary.total_entries == 0
    assert summary.total_points == 0
    assert summary.most_common_habit is None


def test_build_summary_accepts_iterables() -> None:
    habits = (
        Habit("Use a reusable bottle", 2, date(2026, 7, 22))
        for _ in range(2)
    )
    summary = build_summary(habits)
    assert summary.total_entries == 2
    assert summary.total_points == 4
