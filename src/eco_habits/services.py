"""Application services for EcoHabits CLI."""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from typing import Iterable

from .models import Habit


@dataclass(frozen=True, slots=True)
class HabitSummary:
    """Aggregate statistics for a collection of habits."""

    total_entries: int
    total_points: int
    most_common_habit: str | None


def build_summary(habits: Iterable[Habit]) -> HabitSummary:
    """Calculate aggregate values for a collection of habits."""
    habit_list = list(habits)
    names = Counter(habit.name for habit in habit_list)
    most_common = names.most_common(1)[0][0] if names else None
    return HabitSummary(
        total_entries=len(habit_list),
        total_points=sum(habit.points for habit in habit_list),
        most_common_habit=most_common,
    )
