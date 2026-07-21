# Contributing Guidelines

Thank you for your interest in contributing to the **Calculator-Git-Practice** project!

This repository was created to practice professional Git and GitHub workflows, including feature branching, pull requests, merge conflicts, rebasing, and collaborative development. Please follow the guidelines below to ensure a consistent and organized workflow.

---

# Project Workflow

Follow the steps below when contributing to this project:

1. Update your local `main` branch.
2. Create a new feature branch.
3. Implement your changes.
4. Commit your changes using Conventional Commits.
5. Push your branch to GitHub.
6. Create a Pull Request (PR).
7. Resolve any merge conflicts if they occur.
8. Merge the Pull Request into `main`.

---

# Branch Naming Convention

Create a separate branch for every feature, bug fix, or documentation update.

### Feature Branches

```text
feature/<feature-name>
```

Examples:

```text
feature/addition
feature/subtraction
feature/multiplication
feature/division
feature/exponent
feature/modulus
```

### Bug Fix Branches

```text
fix/<bug-name>
```

Example:

```text
fix/division-by-zero
```

### Documentation Branches

```text
docs/<change-name>
```

Example:

```text
docs/update-readme
```

---

# Commit Message Convention

This project follows the **Conventional Commits** specification.

### Format

```text
type: short description
```

### Common Commit Types

| Type | Description |
|------|-------------|
| `feat` | Introduces a new feature |
| `fix` | Fixes a bug |
| `docs` | Documentation changes |
| `refactor` | Improves code without changing functionality |
| `test` | Adds or updates tests |

### Examples

```text
feat: add multiplication operation
fix: handle division by zero
docs: add contributing guidelines
refactor: improve calculator functions
test: add unit tests
```

---

# Pull Request Guidelines

Before creating a Pull Request:

- Ensure your code works correctly.
- Test any new functionality.
- Keep changes focused on a single feature or fix.
- Update documentation if necessary.
- Resolve merge conflicts before requesting a review.

Each Pull Request should include:

- A brief summary of the changes.
- The reason for the changes.
- Any testing performed.

---

# Code Review Guidelines

When reviewing code:

- Check that the feature works as expected.
- Verify code readability and naming conventions.
- Suggest improvements respectfully.
- Keep feedback constructive and professional.

Example:

✅ Good:

> Consider adding validation for division by zero to prevent runtime errors.

❌ Avoid:

> This code is wrong.

---

# Handling Merge Conflicts

If a merge conflict occurs:

1. Pull or merge the latest changes from `main`.

```bash
git merge main
```

or

```bash
git rebase main
```

2. Open the conflicted files.

3. Remove Git conflict markers:

```text
<<<<<<< HEAD
=======
>>>>>>> main
```

4. Keep the correct code.

5. Stage the resolved files:

```bash
git add .
```

6. Complete the merge or rebase.

For merge:

```bash
git commit
```

For rebase:

```bash
git rebase --continue
```

---

# Merge vs Rebase

### Use Merge

Use `git merge` when you want to preserve the complete branch history.

```bash
git merge main
```

### Use Rebase

Use `git rebase` to keep your feature branch up to date with the latest changes from `main` before opening or updating a Pull Request.

```bash
git rebase main
```

If the branch has already been pushed, update the remote branch using:

```bash
git push --force-with-lease
```

---

# Git Stash

Use Git Stash to temporarily save unfinished work.

Save changes:

```bash
git stash
```

View saved stashes:

```bash
git stash list
```

Restore the latest stash:

```bash
git stash pop
```

---

# Git Restore

Use Git Restore to discard unwanted local changes.

Restore a modified file:

```bash
git restore <file-name>
```

Unstage a staged file:

```bash
git restore --staged <file-name>
```

---

# Testing

Before submitting a Pull Request:

- Verify all calculator operations work correctly.
- Test newly added features.
- Ensure existing functionality is not broken.

---

# Reporting Issues

When reporting a bug, include:

- A clear description of the issue.
- Steps to reproduce it.
- Expected behavior.
- Actual behavior.

Providing screenshots or error messages (if applicable) is encouraged.

---

# General Best Practices

- Keep commits small and meaningful.
- Write clear commit messages.
- Do not commit unnecessary files.
- Pull the latest changes before starting new work.
- Create a new branch for every feature or fix.
- Follow the project's Git workflow.

---

# Thank You

Thank you for contributing to the **Calculator-Git-Practice** project!

Following these guidelines helps maintain a clean, consistent, and collaborative development workflow.