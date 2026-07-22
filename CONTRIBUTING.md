# Contributing Guide

Thank you for contributing to EcoHabits CLI.

## Development workflow

1. Create or select a GitHub issue.
2. Create a focused branch, such as `feature/export-csv`.
3. Implement one small, reviewable change.
4. Add or update automated tests.
5. Run `pytest` locally.
6. Open a pull request and link the issue with `Closes #N`.
7. Request a review from your collaborator.

## Commit style

Use concise, imperative commit messages. Conventional Commit prefixes are encouraged:

```text
feat: add CSV export command
fix: handle invalid JSON records
ci: run tests with GitHub Actions
```

## Co-authored commits

When two people contribute to the same commit, add a co-author trailer after a blank line:

```bash
git commit -m "feat: add CSV export command

Co-authored-by: Collaborator Name <email-associated-with-github>"
```

Use an email address connected to the collaborator's GitHub account. A GitHub-provided `noreply` address is acceptable.

## Pull request expectations

- Keep the scope limited to one issue.
- Explain the implementation and relevant trade-offs.
- Include tests for new behavior.
- Update documentation when user-facing behavior changes.
- Do not include generated files, virtual environments, or local data files.
