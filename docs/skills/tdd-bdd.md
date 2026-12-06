# TDD + BDD

Drives new behavior through two altitudes of the same red-green-refactor
loop: a BDD scenario specs the observable behavior in language a
stakeholder can read, then TDD specs the units of code that make it pass.

Trigger: `/tdd-bdd`

## How It Works

1. **Decide if BDD earns its keep** — a non-engineer reader or multiple
   distinct outcomes justify a scenario; a private helper or solo-stakeholder
   script skips straight to TDD.
2. **Reuse an existing BDD setup** if one exists (`features/` dir,
   `pytest-bdd`, `behave`); otherwise ask once before adding a framework.
3. **Write one `Given/When/Then` scenario per outcome**, run it, confirm it
   fails for a real reason — the acceptance-level red.
4. **TDD the implementation** slice by slice: failing unit test, minimum
   code to pass, refactor, rerun.
5. **Rerun the scenario** — it should now pass end-to-end; a gap here means
   a missing unit test, not a patched step definition.
6. **Refactor at the scenario level too** — dedupe steps, structure only,
   never behavior.
7. **Clean up** — no skipped scenarios, no commented-out tests, every step
   wired to real code.

## Stop Condition

If no BDD framework is present and the user hasn't named one, the skill
asks once before adding a dependency, or confirms skipping BDD for this
feature and going straight to unit-level TDD.

## Notes

- Solo-stakeholder internal tooling rarely needs the BDD layer — see
  [New Project](new-project.md) for wiring `pytest-bdd` into a project that
  does.
- `pytest-bdd` runs scenarios through the existing pytest invocation;
  `behave` is a separate runner — match whichever the project already uses.
- A scenario that only passes because its step definition was special-cased
  for the test data isn't green, it's theater.
