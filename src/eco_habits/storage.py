"""JSON persistence for EcoHabits CLI."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .models import Habit


class HabitRepository:
    """Persist and retrieve habits from a JSON file."""

    def __init__(self, path: Path) -> None:
        self.path = path

    def load(self) -> list[Habit]:
        """Load all habit entries from disk."""
        if not self.path.exists():
            return []

        try:
            raw_data: Any = json.loads(self.path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise ValueError(f"The file {self.path} contains invalid JSON.") from exc

        if not isinstance(raw_data, list):
            raise ValueError("The data file must contain a JSON array.")

        return [Habit.from_dict(item) for item in raw_data]

    def save(self, habits: list[Habit]) -> None:
        """Save all habit entries to disk."""
        self.path.parent.mkdir(parents=True, exist_ok=True)
        payload = [habit.to_dict() for habit in habits]
        self.path.write_text(
            json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )

    def add(self, habit: Habit) -> None:
        """Append one habit entry and persist the updated collection."""
        habits = self.load()
        habits.append(habit)
        self.save(habits)
