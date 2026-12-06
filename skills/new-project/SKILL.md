---
name: new-project
description: Scaffold a new Python project with standard tooling — a miniforge conda environment, ruff, pytest, pre-commit, a src layout, and pyproject.toml. Use when starting a new Python project from scratch.
---

# New Python Project Setup

Scaffold a new Python project with standard tooling.

## Steps

1. Ask the user for: project name, brief description, Python version (default 3.12), and whether to wire in BDD scaffolding (`pytest-bdd`) alongside pytest — default no for scripts/personal tools, yes if the project has outside stakeholders or acceptance criteria to track. See the `/tdd-bdd` skill for the workflow this scaffolding supports.
2. Check the target directory: if it already exists and is non-empty, or is already inside a git repo (`git rev-parse --git-dir`), stop and confirm with the user before scaffolding into it.
3. **Create a miniforge conda environment** for the project (preferred over venv/uv — matches the user's work setup):
   ```bash
   conda create -n <project_name> python=3.12 -y
   conda run -n <project_name> python --version   # verify; `conda activate` doesn't work in non-interactive shells
   ```
   Fall back to `venv` only if the user explicitly asks or conda is unavailable. If an env with that name already exists, ask before reusing or recreating it.
4. Create the project structure:

```
project_name/
├── src/project_name/
│   ├── __init__.py
│   └── main.py
├── tests/
│   ├── __init__.py
│   ├── test_main.py
│   └── features/            # only if BDD scaffolding was requested
│       ├── example.feature
│       └── test_example.py  # step definitions, via pytest-bdd
├── pyproject.toml
├── requirements.txt
├── .env.example
├── .gitignore
├── .pre-commit-config.yaml
├── README.md
└── CLAUDE.md
```

5. Generate `pyproject.toml` with:
   - Project metadata
   - `[tool.ruff]` config (line-length=120, target Python version)
   - `[tool.pytest.ini_options]` config
   - `[project.optional-dependencies]` with dev deps (pytest, ruff, pre-commit; add `pytest-bdd` if BDD scaffolding was requested)
6. If BDD scaffolding was requested, write one example scenario in
   `tests/features/example.feature` (`Given/When/Then`) and its step
   definitions in `tests/features/test_example.py` via `pytest-bdd`'s
   `scenarios()`/`@given`/`@when`/`@then` decorators, wired to a trivial
   real function in `src/project_name/` — not a stub — so
   `pytest tests/` picks it up immediately and the first run demonstrates
   a real red-to-green cycle. Otherwise skip this step.
7. Generate `.gitignore` for Python (venv, __pycache__, .env, *.pyc, dist/, *.egg-info/) **before** the first commit. Seed `.env.example` with placeholder values only (`API_KEY=your-key-here`) — never copy or read a real `.env` to build it.
8. Generate `.pre-commit-config.yaml` so lint/format run before every commit, not just when someone remembers to:
   ```yaml
   repos:
     - repo: https://github.com/pre-commit/pre-commit-hooks
       rev: v5.0.0
       hooks:
         - id: trailing-whitespace
         - id: end-of-file-fixer
         - id: check-yaml
     - repo: https://github.com/astral-sh/ruff-pre-commit
       rev: v0.11.13
       hooks:
         - id: ruff
           args: [--fix]
         - id: ruff-format
   ```
   Then `conda run -n <project_name> pip install pre-commit && conda run -n <project_name> pre-commit install` so the hook is actually active in this clone, not just checked in.
9. Generate a minimal `CLAUDE.md` with project conventions.
10. Initialize git repo: `git init`, then `git status` to confirm `.env` and other ignored files are not listed, then `git add -A && git commit -m "feat: initial project scaffold"` — pre-commit runs on this first commit too, so it's clean from commit one.
11. Create GitHub repo if requested: `gh repo create` — confirm public vs private with the user, and push the initial commit.
12. Set up branch protection using the flexible approach (PRs required, admin bypass) — this needs the repo pushed to GitHub first; skip with a note if the project stays local. Use the `/protect-main` skill.
