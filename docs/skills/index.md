# Skills Overview

The Claude Code Toolkit ships with 34 built-in skills that automate common development and data engineering workflows. Each skill is a structured procedure that Claude follows step-by-step, ensuring consistent, high-quality results.

## Skills by Category

### Git and GitHub

| Skill | Description |
|-------|-------------|
| [PR Workflow](pr.md) | Lint, test, branch, commit, and open a pull request in one pass |
| [TODO to Issues](todo.md) | File roadmap items and inline TODO/FIXME comments as GitHub issues |
| [Review PR](review-pr.md) | Check out a PR, review the diff, run tests, and post feedback |
| [Protect Main](protect-main.md) | Apply branch protection rules via the GitHub API |
| [Cleanup Branches](cleanup-branches.md) | Delete local and remote branches that have been merged to main |
| [Git Rescue](git-rescue.md) | Recover lost commits, undo bad rebases/resets, and restore deleted branches |
| [Git Guardrails](git-guardrails.md) | Install a hook that blocks force-push, reset --hard, and other destructive git commands |
| [Secrets Audit](secrets-audit.md) | Scan the working tree, tracked files, and git history for exposed credentials |
| [PII Audit](pii-audit.md) | Scan data files, code, and git history for exposed personal information |

### Data Engineering

| Skill | Description |
|-------|-------------|
| [Data Profile](data-profile.md) | Generate a data quality report for CSV, Parquet, Excel, or database tables |
| [API Explore](api-explore.md) | Hit a public API, inspect the response, and generate a typed Python client |
| [ETL Scaffold](etl-scaffold.md) | Create a standard Extract-Transform-Load pipeline with Pydantic validation |
| [Backfill](backfill.md) | Idempotent, resumable, gap-aware historical data loads |
| [Migrate](migrate.md) | Versioned, reversible schema migrations for SQLite, Turso, and DuckDB |
| [Data Diff](data-diff.md) | Compare two datasets and report schema, row-count, and value differences |
| [ML Experiment](ml-experiment.md) | Scaffold or audit a model-training script for seeds, leakage, and baselines |

### Trading

| Skill | Description |
|-------|-------------|
| [MC Analysis](mc-analysis.md) | Monte Carlo + walk-forward validation, writing a strategy research report |
| [Trade Review](trade-review.md) | Analyze closed trades and compare live P&L against the backtest |
| [Add Event Source](add-event-source.md) | Onboard a new economic event to the forex trading bot |

### Project Setup

| Skill | Description |
|-------|-------------|
| [New Project](new-project.md) | Scaffold a Python project with pyproject.toml, ruff, pytest, and git |
| [Wizard](wizard.md) | Generate an interactive bash wizard for manual setup or migration steps only a human can do |

### Web Development

| Skill | Description |
|-------|-------------|
| [New Web App](new-web-app.md) | Scaffold a React + Vite + TypeScript web app with standard tooling |
| [Deploy Web App](deploy-web-app.md) | Deploy or debug a Vite/React or Next.js app to Vercel, Netlify, or Docker |
| [UI Components](ui-components.md) | Build typed, accessible React components matching the project's styling approach |

### Code Quality

| Skill | Description |
|-------|-------------|
| [Lint Fix](lint-fix.md) | Auto-detect the project linter and fix all errors without manual intervention |

### Testing

| Skill | Description |
|-------|-------------|
| [TDD + BDD](tdd-bdd.md) | Spec behavior as a BDD scenario, then implement it via TDD red-green-refactor |

### Dashboards and Visualization

| Skill | Description |
|-------|-------------|
| [Deploy Streamlit](deploy-streamlit.md) | Deploy or debug a Streamlit app locally, on Streamlit Cloud, or via Docker |
| [New Dashboard](new-dashboard.md) | Scaffold a Streamlit or Shiny dashboard over your data source |
| [Data Visualization](visualization.md) | Create clear, honest charts following Edward Tufte and Stephen Few principles |
| [Infographic Design](infographic-design.md) | Design a single-page infographic with one clear takeaway and strict visual hierarchy |

### Debugging and Research

| Skill | Description |
|-------|-------------|
| [Diagnosing Bugs](diagnosing-bugs.md) | A disciplined loop for hard bugs: build a red-capable feedback loop before hypothesizing |
| [Research](research.md) | Delegate a factual investigation to a background agent that writes cited findings to a file |
| [Review Gauntlet](review-gauntlet.md) | Hostile review, end-to-end verification, and an over-engineering cleanup pass, in order |

### Workflow

| Skill | Description |
|-------|-------------|
| [Queue](queue.md) | Append incoming tweaks/corrections to the task tracker instead of dropping the in-progress task |

## How Skills Work

Skills are defined as step-by-step markdown instructions in `skills/*/SKILL.md`. When you ask Claude to perform one of these tasks, it follows the procedure exactly, using the appropriate CLI tools (`gh`, `git`, `ruff`, `pytest`, etc.) and applying the good-practice patterns documented in each skill.

!!! tip "Invoking a skill"
    You do not need to name the skill explicitly. Asking "open a PR for my changes" will trigger the PR Workflow skill. Asking "profile this CSV" will trigger Data Profile. Claude matches your intent to the appropriate skill automatically.

## Customization

Each skill can be extended or overridden by editing its `SKILL.md` file in the `skills/` directory. Project-specific conventions defined in `CLAUDE.md` take precedence over skill defaults when there is a conflict.
