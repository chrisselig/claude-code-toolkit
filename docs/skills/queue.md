# Queue

Appends incoming tweaks, changes, and corrections to the task tracker
instead of dropping the in-progress task to handle them. The rule it
enforces: finishing what's running is the default; new requests wait their
turn unless they invalidate what's running right now.

Trigger: `/queue`, or just propose a change while another task is in progress.

## How It Works

1. A correction/tweak arrives while a task is `in_progress`.
2. **Exception check** — if it says the current step is itself wrong right
   now (not a future preference), stop immediately and fix it. Otherwise:
3. **Append** it as a new task via `TaskCreate`, behind the current task and
   anything already queued — arrival order only, never reprioritized by
   size or recency.
4. **Finish the current task for real** — verified, not just stopped.
5. **Pull the next task in arrival order.**
6. **Repeat** the same exception check for every later arrival.
7. **Don't report done while any task is still open** — blocked tasks get
   surfaced together at the end, not one at a time.

## Stop Condition

Keeps working until every task in the tracker is `completed`. Tasks that
need user input are marked blocked and surfaced together rather than
stalling the whole queue.

## Notes

- Plain questions aren't queue items — answered inline, since they don't
  change what's being built.
- An explicit "drop everything, this is urgent" is the user overriding the
  queue, not a violation of it.
- The task tracker survives context compression; still restate what's
  outstanding on the next check-in.
