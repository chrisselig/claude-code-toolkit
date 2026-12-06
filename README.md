# Claude Code Toolkit

**[View the full documentation](https://chrisselig.github.io/claude-code-toolkit/)**

A collection of reusable [Claude Code](https://claude.com/claude-code) skills and commands for Python data engineering, Git/GitHub workflows, and dashboard development.

These are the global skills and commands I use across all my projects. They live in `~/.claude/skills/` and `~/.claude/commands/` and are available in every Claude Code session regardless of which project I'm in.

---

## Quick Start

```bash
# Clone into your home directory
git clone git@github.com:chrisselig/claude-code-toolkit.git ~/claude-code-toolkit
cd ~/claude-code-toolkit

# Symlink into Claude Code's config
./scripts/sync-skills.sh

# One-time: auto-run that sync after every future `git pull`/merge
git config core.hooksPath .githooks
```

Or copy individual files:

```bash
# Just want the PR skill?
cp -r ~/claude-code-toolkit/skills/pr ~/.claude/skills/
```

### Keeping skills in sync

`git config core.hooksPath .githooks` (above) makes every `git pull` into
this clone re-run `scripts/sync-skills.sh` automatically, so a newly merged
skill or command is symlinked into `~/.claude/` without a manual step.
Without that one-time config, run `./scripts/sync-skills.sh` yourself after
pulling.

---

## Windows Setup (Step-by-Step)

New to the command line? This guide uses **Git Bash**, which gives you a Unix-style terminal on Windows so the commands below work exactly as written. Follow it top to bottom.

### 1. Install the prerequisites

- **Git for Windows** — download from [git-scm.com/download/win](https://git-scm.com/download/win) and install with the default options. This includes **Git Bash**, the terminal you'll use below.
- **Claude Code** — if you haven't installed it yet, follow the [official install guide](https://docs.claude.com/en/docs/claude-code/setup).

### 2. Open Git Bash

Click the **Start** menu, type `Git Bash`, and open it. A dark terminal window appears. Every command below goes in this window — type it (or copy/paste) and press **Enter**.

> **Tip:** to paste into Git Bash, use **right-click** or **Shift+Insert** (Ctrl+V may not work).

### 3. Clone the toolkit

```bash
git clone https://github.com/chrisselig/claude-code-toolkit.git ~/claude-code-toolkit
```

This downloads the toolkit into a folder named `claude-code-toolkit` in your home directory (`C:\Users\YourName\claude-code-toolkit`).

### 4. Copy the skills and commands into Claude Code

```bash
# Create the Claude Code folders if they don't exist yet
mkdir -p ~/.claude/skills ~/.claude/commands

# Copy everything over
cp -r ~/claude-code-toolkit/skills/* ~/.claude/skills/
cp -r ~/claude-code-toolkit/commands/* ~/.claude/commands/
```

### 5. Verify it worked

```bash
ls ~/.claude/skills
ls ~/.claude/commands
```

You should see a list of folders (like `pr` and `new-dashboard`) and files (like `status.md`). Now open Claude Code and type `/` — the new skills and commands will show up in the list.

### Updating later

When the toolkit changes, pull the latest version and copy the files again:

```bash
cd ~/claude-code-toolkit
git pull
cp -r ~/claude-code-toolkit/skills/* ~/.claude/skills/
cp -r ~/claude-code-toolkit/commands/* ~/.claude/commands/
```

---

## Mac Setup (Step-by-Step)

New to the command line? This guide uses the built-in **Terminal** app, so the
commands below work exactly as written. Follow it top to bottom.

### 1. Install the prerequisites

- **Xcode Command Line Tools** — this gives you `git`. Open Terminal (see step 2)
  and run `xcode-select --install`, then click **Install** in the popup that
  appears. This can take a few minutes.
- **Claude Code** — if you haven't installed it yet, follow the
  [official install guide](https://docs.claude.com/en/docs/claude-code/setup).

### 2. Open Terminal

Press **Cmd+Space** to open Spotlight, type `Terminal`, and press **Enter**. A
window with a text prompt appears. Every command below goes in this window —
type it (or copy/paste) and press **Enter**.

> **Tip:** to paste into Terminal, use **Cmd+V**.

### 3. Clone the toolkit

```bash
git clone https://github.com/chrisselig/claude-code-toolkit.git ~/claude-code-toolkit
```

This downloads the toolkit into a folder named `claude-code-toolkit` in your
home directory (`/Users/YourName/claude-code-toolkit`).

### 4. Copy the skills and commands into Claude Code

```bash
# Create the Claude Code folders if they don't exist yet
mkdir -p ~/.claude/skills ~/.claude/commands

# Copy everything over
cp -r ~/claude-code-toolkit/skills/* ~/.claude/skills/
cp -r ~/claude-code-toolkit/commands/* ~/.claude/commands/
```

### 5. Verify it worked

```bash
ls ~/.claude/skills
ls ~/.claude/commands
```

You should see a list of folders (like `pr` and `new-dashboard`) and files
(like `status.md`). Now open Claude Code and type `/` — the new skills and
commands will show up in the list.

### Updating later

When the toolkit changes, pull the latest version and copy the files again:

```bash
cd ~/claude-code-toolkit
git pull
cp -r ~/claude-code-toolkit/skills/* ~/.claude/skills/
cp -r ~/claude-code-toolkit/commands/* ~/.claude/commands/
```

---

## What's Included

### Skills (interactive workflows)

Skills are multi-step workflows triggered with `/skill-name`. They guide Claude through a structured process.

| Skill | Trigger | Description |
|-------|---------|-------------|
| [PR](skills/pr/) | `/pr` | Lint, test, branch, commit, push, create PR — the full workflow |
| [TODO to Issues](skills/todo/) | `/todo` | File roadmap items and inline TODO/FIXME comments as GitHub issues |
| [Data Profile](skills/data-profile/) | `/data-profile` | Profile a CSV/Parquet/DB table for data quality issues |
| [API Explore](skills/api-explore/) | `/api-explore` | Hit an API, inspect the response, generate a typed Python client |
| [ETL Scaffold](skills/etl-scaffold/) | `/etl-scaffold` | Create a standard Extract-Transform-Load pipeline project |
| [Deploy Streamlit](skills/deploy-streamlit/) | `/deploy-streamlit` | Deploy or debug a Streamlit dashboard |
| [Lint Fix](skills/lint-fix/) | `/lint-fix` | Auto-detect linter and fix all errors autonomously |
| [New Project](skills/new-project/) | `/new-project` | Scaffold a new Python project with standard tooling |
| [New Web App](skills/new-web-app/) | `/new-web-app` | Scaffold a React + Vite + TypeScript web app with standard tooling |
| [Deploy Web App](skills/deploy-web-app/) | `/deploy-web-app` | Deploy or debug a Vite/React or Next.js app to Vercel, Netlify, or Docker |
| [UI Components](skills/ui-components/) | `/ui-components` | Build typed, accessible React components matching the project's styling approach |
| [Protect Main](skills/protect-main/) | `/protect-main` | Check and apply branch protection rules |
| [Review PR](skills/review-pr/) | `/review-pr` | Checkout, review code, run tests, provide feedback on a PR |
| [Cleanup Branches](skills/cleanup-branches/) | `/cleanup-branches` | Delete all merged local and remote branches |
| [Git Rescue](skills/git-rescue/) | `/git-rescue` | Recover lost commits, undo bad rebases/resets, restore deleted branches |
| [Secrets Audit](skills/secrets-audit/) | `/secrets-audit` | Scan working tree, tracked files, and git history for exposed credentials |
| [PII Audit](skills/pii-audit/) | `/pii-audit` | Scan data files, code, and git history for exposed personal information |
| [Data Diff](skills/data-diff/) | `/data-diff` | Compare two datasets: schema, row counts, key-level mismatches, drift |
| [ML Experiment](skills/ml-experiment/) | `/ml-experiment` | Scaffold or audit a model-training script for seeds, leakage, and baselines |
| [Data Visualization](skills/visualization/) | `/visualization` | Create clear, honest charts following Tufte and Few principles |
| [Infographic Design](skills/infographic-design/) | `/infographic-design` | Design a single-page infographic with one clear takeaway |
| [Backfill](skills/backfill/) | `/backfill` | Idempotent, resumable, gap-aware historical data loads |
| [Migrate](skills/migrate/) | `/migrate` | Versioned, reversible schema migrations for SQLite/Turso/DuckDB |
| [New Dashboard](skills/new-dashboard/) | `/new-dashboard` | Scaffold a Streamlit or Shiny dashboard over your data source |
| [MC Analysis](skills/mc-analysis/) | `/mc-analysis` | Monte Carlo + walk-forward validation → strategy research report |
| [Trade Review](skills/trade-review/) | `/trade-review` | Analyze closed trades; compare live P&L vs backtest for drift |
| [Add Event Source](skills/add-event-source/) | `/add-event-source` | Onboard a new economic event to the forex trading bot |
| [Git Guardrails](skills/git-guardrails/) | `/git-guardrails` | Install a hook that blocks force-push, reset --hard, and other destructive git commands |
| [Wizard](skills/wizard/) | `/wizard` | Generate an interactive bash wizard for manual setup or migration steps only a human can do |
| [Diagnosing Bugs](skills/diagnosing-bugs/) | `/diagnosing-bugs` | A disciplined loop for hard bugs: build a red-capable feedback loop before hypothesizing |
| [Research](skills/research/) | `/research` | Delegate a factual investigation to a background agent that writes cited findings to a file |
| [TDD + BDD](skills/tdd-bdd/) | `/tdd-bdd` | Spec behavior as a BDD scenario, then implement it via TDD red-green-refactor |
| [Queue](skills/queue/) | `/queue` | Append incoming tweaks/corrections to the task tracker instead of dropping the in-progress task |
| [Review Gauntlet](skills/review-gauntlet/) | `/review-gauntlet` | Hostile review, end-to-end verification, and an over-engineering cleanup pass, in order |

### Commands (quick actions)

Commands are triggered with `/command-name` and run a focused task.

| Command | Trigger | Description |
|---------|---------|-------------|
| [Status](commands/status.md) | `/status` | Git status, recent commits, open PRs, lint/test health |
| [Test](commands/test.md) | `/test` | Run test suite, diagnose and fix failures |
| [Coverage](commands/coverage.md) | `/coverage` | Test coverage report with untested code highlighted |
| [Dependencies](commands/deps.md) | `/deps` | Audit for outdated, vulnerable, or missing packages |
| [Release](commands/release.md) | `/release` | Semver tag + GitHub release with auto-generated notes |
| [DB Schema](commands/db-schema.md) | `/db-schema` | Inspect, compare, or diff database schemas |
| [Cron](commands/cron.md) | `/cron` | List, add, validate, or remove cron jobs |
| [Env Setup](commands/env-setup.md) | `/env-setup` | Set up or verify a Python dev environment |
| [Log Triage](commands/log-triage.md) | `/log-triage` | Parse Loguru logs, group errors, summarize an unattended run |
| [Healthcheck](commands/healthcheck.md) | `/healthcheck` | Verify a scheduled job landed: freshness, volume, continuity |

---

## My Workflow

I build Python data projects that follow this pattern:

```
Free API / CSV / Excel
        │
        ▼
   ┌─────────┐
   │ Extract  │  httpx, pandas, polars
   └────┬─────┘
        │
   ┌────▼─────┐
   │ Transform │  polars, Pydantic validation
   └────┬─────┘
        │
   ┌────▼─────┐
   │   Load    │  MotherDuck, Turso, SQLite
   └────┬─────┘
        │
   ┌────▼──────┐
   │ Dashboard  │  Streamlit, Shiny
   └────────────┘
```

These skills and commands are designed around this workflow. They assume:

- **Python 3.12+** with a miniforge conda environment (preferred) or venv
- **Git + GitHub** with conventional commits and PRs
- **ruff** for linting (falls back to flake8)
- **pytest** for testing
- **Pydantic** for data validation
- **polars** preferred over pandas for large data
- **Loguru** for logging

---

## Skill Anatomy

Each skill lives in its own directory with a `SKILL.md` file:

```
skills/
└── data-profile/
    └── SKILL.md
```

A good skill file has:

1. **Title** — what it does in 3-5 words
2. **Steps** — numbered, specific actions for Claude to follow
3. **Good/Bad examples** — concrete code showing the right and wrong way
4. **Notes** — edge cases, preferences, gotchas

Example structure:

```markdown
# Skill Name

Brief description.

## Steps

1. First step
2. Second step
3. ...

## Examples

### Scenario Name

**BAD** — why this is wrong:
\```python
bad_code()
\```

**GOOD** — why this is right:
\```python
good_code()
\```

## Notes

- Important caveat
- Edge case to handle
```

---

## Development Setup

```bash
# Install dev dependencies (mkdocs-material, ruff, pre-commit)
uv sync

# Enable pre-commit hooks
pre-commit install
```

---

## Contributing

This is a personal toolkit, but if you find it useful:

1. Fork it
2. Add your own skills/commands
3. Submit a PR if you think others would benefit

---

## License

MIT
