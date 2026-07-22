# EcoHabits CLI

EcoHabits CLI is a lightweight Python command-line application for recording sustainable daily actions and tracking their impact through a simple points system.

## Features

- Record habits with a name, date, and point value.
- List all saved habit entries.
- Display aggregate statistics.
- Store data locally in a human-readable JSON file.
- Run automated tests with `pytest`.
- Collaborate through structured issues and pull requests.

## Requirements

- Python 3.10 or newer.

## Installation

Clone the repository and create a virtual environment:

```bash
git clone https://github.com/YOUR-USERNAME/eco-habits-cli.git
cd eco-habits-cli
python -m venv .venv
```

Activate the environment:

```bash
# macOS or Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Install the project and development dependencies:

```bash
python -m pip install -e ".[dev]"
```

## Usage

Add a habit:

```bash
eco-habits add "Ride a bicycle" --points 5
```

Add a habit for a specific date:

```bash
eco-habits add "Recycle glass" --points 3 --date 2026-07-22
```

List saved habits:

```bash
eco-habits list
```

Display a summary:

```bash
eco-habits summary
```

Use a custom data file:

```bash
eco-habits --data-file personal_habits.json list
```

## Development

Run the test suite:

```bash
pytest
```

The source code follows a small layered structure:

```text
src/eco_habits/
├── cli.py       # Command-line interface
├── models.py    # Domain models and validation
├── services.py  # Application calculations
└── storage.py   # JSON persistence
```

## Contributing

Read [`CONTRIBUTING.md`](CONTRIBUTING.md) before submitting changes. Suggested tasks are documented in [`ISSUES.md`](ISSUES.md) and are also available as GitHub issue templates.

For a co-authored contribution, follow the workflow in [`docs/PAIR_EXTRAORDINAIRE.md`](docs/PAIR_EXTRAORDINAIRE.md).

## License

This project is distributed under the MIT License.
