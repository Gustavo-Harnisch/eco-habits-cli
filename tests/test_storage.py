from datetime import date

import pytest

from eco_habits.models import Habit
from eco_habits.storage import HabitRepository


def test_repository_adds_and_loads_habit(tmp_path) -> None:
    repository = HabitRepository(tmp_path / "habits.json")
    expected = Habit("Save water", 4, date(2026, 7, 22))

    repository.add(expected)

    assert repository.load() == [expected]


def test_repository_returns_empty_list_when_file_is_missing(tmp_path) -> None:
    repository = HabitRepository(tmp_path / "missing.json")
    assert repository.load() == []


def test_repository_rejects_invalid_json(tmp_path) -> None:
    path = tmp_path / "invalid.json"
    path.write_text("not-json", encoding="utf-8")

    with pytest.raises(ValueError, match="invalid JSON"):
        HabitRepository(path).load()


def test_repository_rejects_non_array_json(tmp_path) -> None:
    path = tmp_path / "invalid-shape.json"
    path.write_text('{"name": "Recycle"}', encoding="utf-8")

    with pytest.raises(ValueError, match="JSON array"):
        HabitRepository(path).load()
