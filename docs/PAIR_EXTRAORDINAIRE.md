# Pair Extraordinaire Workflow

This workflow helps two contributors create a legitimate co-authored pull request.

1. Upload this project to a new GitHub repository.
2. Create the included issues from the GitHub templates.
3. Assign one issue to your collaborator.
4. Work on a branch other than `main`.
5. Make a meaningful contribution together.
6. Include both contributors in at least one commit using a `Co-authored-by` trailer.
7. Push the branch and open a pull request.
8. Confirm that GitHub displays both contributors on the commit.
9. Review and merge the pull request.

Example:

```bash
git checkout -b feature/export-csv
git add .
git commit -m "feat: add CSV export command

Co-authored-by: Example Collaborator <email-associated-with-github>"
git push -u origin feature/export-csv
```

Do not share passwords, personal access tokens, or account credentials. Collaborate through repository access, branches, commits, reviews, and pull requests.
