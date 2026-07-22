from datetime import date

import pytest

from eco_habits.models import Habit


def test_habit_trims_name() -> None:
    habit = Habit("  Recycle glass  ", 3, date(2026, 7, 22))
    assert habit.name == "Recycle glass"


def test_habit_rejects_empty_name() -> None:
    with pytest.raises(ValueError, match="cannot be empty"):
        Habit("   ", 1, date.today())


def test_habit_rejects_non_positive_points() -> None:
    with pytest.raises(ValueError, match="greater than zero"):
        Habit("Walk to work", 0, date.today())


def test_habit_round_trip() -> None:
    habit = Habit("Ride a bicycle", 5, date(2026, 7, 22))
    assert Habit.from_dict(habit.to_dict()) == habit
