"""Command-line interface for EcoHabits CLI."""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path
from typing import Sequence

from .models import Habit
from .services import build_summary
from .storage import HabitRepository

DEFAULT_DATA_FILE = Path("eco_habits.json")


def build_parser() -> argparse.ArgumentParser:
    """Build and configure the command-line argument parser."""
    parser = argparse.ArgumentParser(
        prog="eco-habits",
        description="Track sustainable habits and calculate impact points.",
    )
    parser.add_argument(
        "--data-file",
        type=Path,
        default=DEFAULT_DATA_FILE,
        help="Path to the JSON data file.",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Record a sustainable habit.")
    add_parser.add_argument("name", help="Habit name.")
    add_parser.add_argument(
        "--points",
        type=int,
        default=1,
        help="Positive point value assigned to the habit.",
    )
    add_parser.add_argument(
        "--date",
        dest="occurred_on",
        type=date.fromisoformat,
        default=date.today(),
        help="Activity date in YYYY-MM-DD format.",
    )

    subparsers.add_parser("list", help="List all recorded habits.")
    subparsers.add_parser("summary", help="Display aggregate statistics.")
    return parser


def run(argv: Sequence[str] | None = None) -> int:
    """Execute the requested command and return a process exit code."""
    parser = build_parser()
    args = parser.parse_args(argv)
    repository = HabitRepository(args.data_file)

    try:
        if args.command == "add":
            habit = Habit(
                name=args.name,
                points=args.points,
                occurred_on=args.occurred_on,
            )
            repository.add(habit)
            print(f"Habit recorded: {habit.name} (+{habit.points} points)")
            return 0

        habits = repository.load()

        if args.command == "list":
            if not habits:
                print("No habits have been recorded yet.")
                return 0

            for index, habit in enumerate(habits, start=1):
                print(
                    f"{index}. {habit.occurred_on.isoformat()} | "
                    f"{habit.name} | {habit.points} points"
                )
            return 0

        if args.command == "summary":
            summary = build_summary(habits)
            print(f"Entries: {summary.total_entries}")
            print(f"Total points: {summary.total_points}")
            print(
                "Most common habit: "
                + (summary.most_common_habit or "No data")
            )
            return 0

    except (KeyError, TypeError, ValueError, OSError) as exc:
        parser.error(str(exc))

    return 1


def main() -> None:
    """Run the command-line application."""
    raise SystemExit(run())


if __name__ == "__main__":
    main()
