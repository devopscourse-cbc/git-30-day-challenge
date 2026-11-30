# Contributing

Thank you for contributing to the git-30-day-challenge project.

## Workflow

1. Create a feature branch from main: `git switch -c feature/<short-name>`
2. Make focused commits (one logical change per commit)
3. Push the branch and open a pull request

Follow the existing code style. Keep commit messages in the imperative mood
("Add multiply function", not "Added multiply function").

## Development setup
Clone the repo and run `git status` to confirm setup.

## Hooks setup (first-time)

Run this once after cloning so your commits and pushes use our quality gates:

    git config core.hooksPath scripts/hooks
