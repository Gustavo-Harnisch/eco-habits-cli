"""Domain models for EcoHabits CLI."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import date
from typing import Any


@dataclass(frozen=True, slots=True)
class Habit:
    """A single sustainable-habit entry."""

    name: str
    points: int
    occurred_on: date

    def __post_init__(self) -> None:
        clean_name = self.name.strip()
        if not clean_name:
            raise ValueError("Habit name cannot be empty.")
        if self.points <= 0:
            raise ValueError("Points must be greater than zero.")
        object.__setattr__(self, "name", clean_name)

    def to_dict(self) -> dict[str, Any]:
        """Serialize the habit to a JSON-compatible dictionary."""
        data = asdict(self)
        data["occurred_on"] = self.occurred_on.isoformat()
        return data

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Habit":
        """Build a habit from persisted JSON data."""
        return cls(
            name=str(data["name"]),
            points=int(data["points"]),
            occurred_on=date.fromisoformat(str(data["occurred_on"])),
        )
