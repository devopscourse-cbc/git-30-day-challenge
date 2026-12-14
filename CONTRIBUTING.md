# Contributing to git-30-day-challenge

## Branching
- `main` is protected and always ready to release.
- Work on a short-lived branch: `feature/<name>`, `fix/<name>` or `chore/<name>`.
- Rebase onto `main` before you open a pull request.

## Commit messages
- Conventional Commits: `feat:`, `fix:`, `docs:`, `chore:`, `ci:`, `test:`, `refactor:`.
- A commit-msg hook refuses any other message.

## Pre-commit
Install the tool once (`sudo apt install pre-commit`), then run in your clone:

    pre-commit install
    pre-commit install --hook-type commit-msg

Each commit then runs whitespace and end-of-file fixes, YAML and merge-marker
checks, a 500 KB file limit, a private-key check, gitleaks, ruff and ruff-format.

## Signed commits
Every commit on `main` is signed with an SSH key; setup is in `docs/SIGNING.md`.
`git log --format='%h %G? %s'` prints `G` for a good signature.

## Pull requests
- Open a pull request into `main`. The `precommit` check must pass.
- One approving review is required, from the code owner in `.github/CODEOWNERS`.
- Resolve every review conversation before merging.
- Keep history linear: no merge commits on `main`.
- Force pushes to `main` and deleting `main` are refused for everyone.
- The owner can bypass the review rule; GitHub then prints "Bypassed rule violations".

## Releases
- Versions follow SemVer, MAJOR.MINOR.PATCH: a breaking change raises MAJOR,
  a new feature raises MINOR, a fix raises PATCH.
- Release tags are annotated and signed: `git tag -s vX.Y.Z -m "release vX.Y.Z"`.
- Never move or delete a tag after it is pushed.
- Release notes: `gh release create vX.Y.Z --generate-notes`.

## Disaster recovery
Step-by-step playbooks are in `docs/RECOVERY.md`.
