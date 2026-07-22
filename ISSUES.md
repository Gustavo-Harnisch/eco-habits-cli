# Suggested Issues

These issues are designed to support incremental development, code review, and collaborative pull requests.

## 1. Export habit data to CSV

**Suggested labels:** `enhancement`, `good first issue`

Add an export command:

```bash
eco-habits export --format csv --output report.csv
```

### Acceptance criteria

- Export the `date`, `name`, and `points` columns.
- Create the output file when it does not exist.
- Support a user-defined output path.
- Add automated tests.
- Document the command in the README.

## 2. Filter records by date range

**Suggested labels:** `enhancement`, `help wanted`

Support optional date filters on the `list` command:

```bash
eco-habits list --from 2026-07-01 --to 2026-07-31
```

### Acceptance criteria

- Accept either boundary or both boundaries.
- Reject a start date later than the end date.
- Preserve the existing behavior when no filters are provided.
- Add automated tests.

## 3. Improve corrupted-data error messages

**Suggested labels:** `bug`, `good first issue`

When the JSON document is valid but an individual record is incomplete or incorrectly typed, display a clear error instead of a traceback.

### Acceptance criteria

- Identify the invalid record number.
- Identify the missing or invalid field.
- Avoid displaying an internal traceback to the end user.
- Add tests for incomplete and malformed records.

## 4. Add activity streaks

**Suggested labels:** `enhancement`, `intermediate`

Display the current activity streak and the longest historical streak in the summary.

### Acceptance criteria

- Count consecutive calendar days with at least one recorded habit.
- Ignore duplicate entries on the same date when calculating streak length.
- Display both current and longest streaks.
- Cover duplicate dates and missing days in tests.

## 5. Configure continuous integration

**Suggested labels:** `ci`, `documentation`

Create a GitHub Actions workflow that runs the test suite for every push and pull request.

### Acceptance criteria

- Test against Python 3.10, 3.11, and 3.12.
- Install development dependencies.
- Run `pytest`.
- Add a workflow-status badge to the README.
