---
name: review-gauntlet
description: Run a diff through hostile review, end-to-end behavioral verification, and an over-engineering cleanup pass, in that order. Use when the user wants a full pre-merge check of their changes, says "run the gauntlet", or asks for adversarial review plus verification plus simplification together instead of one at a time.
---

# Review Gauntlet

Three existing tools, one order. Correctness bugs get found and fixed
before cleanup touches the code, the fix gets proven to actually work, and
only then does the diff get simplified — with a second proof pass after,
since simplification edits code without hunting for bugs itself.

## Steps

1. **Confirm there's a diff to run this against** (uncommitted changes, or
   the current branch vs. its base). If the tree is clean, stop and say so
   instead of running three passes against nothing.
2. **Red: launch the `adversarial-reviewer` agent** against the diff. Let
   it try to break it — logic errors, edge cases, security holes, race
   conditions, silent data loss — before anything else touches the code.
3. **Triage the findings:**
   - `CONFIRMED` findings get fixed now, at the narrowest responsible layer
     — don't widen the diff beyond what the finding actually requires.
   - `PLAUSIBLE` findings are surfaced to the user rather than guessed at —
     don't "fix" something the review itself wasn't sure about.
   - **Stop condition:** a `CONFIRMED` finding on a destructive or
     security-critical path with no obvious fix — stop and ask rather than
     patching blind.
4. **Green: run `/verify`** to exercise the affected flow end-to-end and
   confirm it actually does what it's supposed to — not just "no findings
   left." Skip this step only if the diff has no runtime surface at all
   (docs-only, config-only) and say so explicitly rather than silently
   skipping.
5. **Simplify: run `/simplify`** on the same diff for reuse, simplification,
   and efficiency cleanup. This step changes code; it does not hunt for
   bugs — that was step 2's job, not this one's.
6. **Re-run step 4's verification** after the simplify pass. A cleanup pass
   that "shouldn't have changed behavior" still needs to be checked, not
   assumed — this is the second proof, not a repeat of the first.
7. **Summarize in one pass:** what the adversarial review found and what
   happened to each finding, what verification confirmed (both times), and
   what simplify changed. Don't leave the user to piece together three
   separate tool outputs.

## Examples

### GOOD vs BAD: ordering

**BAD** — simplify first, then adversarial review on the already-rewritten
code, with no re-verification: a bug introduced or exposed by the
simplification pass has nothing checking for it.

**GOOD** — red, fix, verify, simplify, verify again: every edit to the
diff happens before or is followed by a proof step, so nothing lands
unchecked.

### GOOD vs BAD: triage

**BAD** — a `PLAUSIBLE` finding ("might be a race condition here") gets
"fixed" by guessing at a lock placement, with no test proving the race
existed or that the fix closes it.

**GOOD** — `PLAUSIBLE` findings are named to the user with the reasoning
behind them; only `CONFIRMED` findings get an unprompted fix.

## Notes

- This skill orchestrates the `adversarial-reviewer` agent and the
  `/verify` and `/simplify` skills — it doesn't reimplement any of their
  logic. If one of them isn't available in the current environment, stop
  and say which piece is missing rather than approximating it inline.
- For a diff with no runtime surface (pure docs/markdown, like most of
  this repo), `/verify` has nothing to exercise — note that and move
  straight from triage to simplify.
- Don't skip step 2 to save time: `/simplify` explicitly does not hunt for
  bugs, so skipping the adversarial pass means nothing in this sequence
  ever checks correctness.
