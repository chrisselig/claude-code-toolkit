# Review Gauntlet

Runs a diff through three existing tools in one fixed order: hostile
review, end-to-end verification, and an over-engineering cleanup pass —
with a second verification after cleanup, since simplification edits code
without checking for bugs itself.

Trigger: `/review-gauntlet`

## How It Works

1. **Confirm there's a diff** — uncommitted changes or the branch vs. its
   base. Nothing to run against, stop and say so.
2. **Red** — launch the `adversarial-reviewer` agent: logic errors, edge
   cases, security holes, race conditions, silent data loss.
3. **Triage** — `CONFIRMED` findings get fixed at the narrowest layer;
   `PLAUSIBLE` findings are surfaced, not guessed at.
4. **Green** — run `/verify` to exercise the affected flow end-to-end.
5. **Simplify** — run `/simplify` for reuse/efficiency cleanup. Changes
   code; does not hunt for bugs.
6. **Re-verify** — rerun step 4's check after the simplify pass.
7. **Summarize** — findings + outcomes, both verification passes, and what
   simplify changed, in one report.

## Stop Conditions

- No diff present → stops immediately, nothing to review.
- A `CONFIRMED` finding on a destructive/security-critical path with no
  obvious fix → stops and asks instead of patching blind.
- `/verify` has no runtime surface to exercise (docs/config-only diff) →
  notes it explicitly and skips straight to simplify.

## Notes

- Orchestrates the `adversarial-reviewer` agent plus the `/verify` and
  `/simplify` skills — doesn't reimplement any of their logic. Missing
  piece in the environment → stop and name it rather than approximate.
- Skipping the adversarial pass defeats the point: `/simplify` is
  quality-only and never checks correctness on its own.
