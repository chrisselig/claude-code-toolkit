# Testing

This repo has one kind of test: a **structural lint** (`tests/test_toolkit_lint.py`),
run via `uv run pytest -q`. It checks every skill/command/doc file against the house
format described in CLAUDE.md (frontmatter fields, required sections, mirrored docs
pages, nav entries) — there's no runtime behavior to unit-test, since skills/commands
are markdown instructions, not executable code.

CI runs this plus `uv run mkdocs build --strict` on every PR (`.github/workflows/ci.yml`).

When adding a new skill/command, run `uv run pytest -q` locally before opening a PR —
it will fail fast on a missing docs mirror or nav entry.
