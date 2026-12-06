---
name: tdd-bdd
description: Drive new behavior through a BDD scenario at the acceptance level, then implement it via TDD red-green-refactor underneath. Use when building a feature from a spec/ticket, the user says "TDD this" or "write the test first", or acceptance criteria exist that a non-engineer stakeholder needs to read.
argument-hint: "[feature or behavior to build]"
---

# TDD + BDD

TDD and BDD are the same red-green-refactor engine run at two altitudes:
BDD specs the observable behavior in language a stakeholder can read, TDD
specs the units of code underneath it. Skip the altitude that has no
audience; never skip the one that has code.

## Steps

1. **Decide if a BDD scenario earns its keep.** If there's a non-engineer
   reader (PM, QA, a ticket with acceptance criteria) or the feature has
   more than one distinct user-facing outcome, write it. If this is a
   private helper, a one-liner, or a solo-stakeholder internal tool with no
   one to read a scenario, skip to step 4 — Gherkin ceremony nobody reads is
   pure overhead.
2. **Check for an existing BDD setup before adding one.** Look for a
   `features/` dir or a BDD dependency already in the project
   (`pytest-bdd`, `behave`, `cucumber`, `jest-cucumber`). Reuse it. If none
   exists, prefer `pytest-bdd` for Python projects already on pytest — it
   runs scenarios through the same test runner instead of adding a second
   one.
   - **Stop condition:** no framework present and the user hasn't said which
     one to add — ask once, or confirm skipping BDD for this feature.
3. **Write one scenario per observable behavior** in `Given/When/Then`,
   shared setup moved to `Background:`. Run it — it must fail for a real
   reason (undefined step, missing route, missing function), not an
   environment error. That failure is the acceptance-level red.
4. **Drop to TDD for the implementation.** Pick the smallest slice of
   behavior the scenario needs, write one failing unit test for it (red),
   write the minimum code to pass (green), refactor with the test as a
   safety net, rerun the unit suite. Repeat slice by slice until every step
   definition the scenario needs is implemented.
5. **Run the scenario again.** It should now pass end-to-end. If it
   doesn't, the gap is between the unit tests and the acceptance claim —
   find and write the missing unit test; never patch a step definition to
   fake a pass.
6. **Refactor at the scenario altitude too**, once everything is green:
   dedupe repeated steps, move shared Givens into `Background:`. Structure
   only — if a "refactor" changes what a scenario or test asserts, it's a
   behavior change wearing a refactor's name; stop and call it that.
7. **Clean up before calling it done:** no `@wip`/skipped scenarios left in
   the feature file, no commented-out unit tests, every step definition
   wired to real passing code.

## Examples

### GOOD vs BAD: where implementation starts

**BAD** — code first, test backfilled "to be safe":
```python
def apply_discount(total, code): ...  # written first
def test_apply_discount(): assert apply_discount(100, "SAVE10") == 90  # added after, never seen red
```
This test never had a chance to fail on its own logic — it only confirms the
test agrees with whatever the code already does.

**GOOD** — scenario red → unit red → implementation → both green:
```gherkin
Scenario: Valid discount code reduces the total
  Given a cart total of 100
  When the code "SAVE10" is applied
  Then the total is 90
```
Run it — fails (`apply_discount` undefined). Write `test_apply_discount`,
confirm it fails too, implement, watch both go green.

### GOOD vs BAD: scenario scope

**BAD** — one scenario, five unrelated outcomes bundled into ten steps; a
failure anywhere tells you nothing about which behavior broke.

**GOOD** — one scenario per outcome:
```gherkin
Scenario: Expired code is rejected
  Given a cart total of 100
  When the code "EXPIRED5" is applied
  Then the discount is not applied
```
Separate from the valid-code scenario above — each fails independently and
tells you exactly which rule broke.

## Notes

- Solo-stakeholder scripts and internal tooling (this toolkit repo
  included) rarely clear the bar in step 1 — plain TDD at the unit level is
  the right-sized tool; see [New Project](new-project.md) for wiring
  `pytest-bdd` into a project that does need it.
- `pytest-bdd` ties scenarios into the existing pytest run (`uv run pytest`
  picks them up); `behave` runs its own separate command — pick based on
  whether the project already standardized on pytest.
- A scenario that only passes because a step definition was special-cased
  for the test data is not green, it's theater — the step should call the
  real implementation path, not a stub.
