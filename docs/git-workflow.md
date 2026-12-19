# Git Workflow Documentation

## Branching Strategy

This project uses three types of branches:

- **main:** Contains stable and final code.
- **dev:** Used for development and testing.
- **feature:** Used to develop new features.

## Workflow Steps

1. Create a feature branch from dev.
2. Make code changes.
3. Stage changes using git add.
4. Commit changes using git commit.
5. Push the feature branch to GitHub.
6. Create a Pull Request from feature to dev.
7. Review and merge the Pull Request.
8. Create another Pull Request from dev to main.

## Commit Message Examples

- feat: add Python application
- docs: update README
- chore: add gitignore file
- docs: add Git workflow documentation

## Version Control

Git tags are used to identify project releases.

Example: v1.0.0