---
name: queue
description: Append incoming tweaks, changes, or corrections to the task tracker instead of dropping the in-progress task to handle them immediately. Use when the user proposes a change, fix, or new idea while another task is still in progress, or says "queue this" / "add that to the queue".
argument-hint: "[correction or tweak to queue]"
---

# Queue

The failure mode this exists to prevent: every new message from the user
becomes the new top priority, so nothing already in progress ever actually
finishes — work thrashes sideways instead of landing. Default to finishing
what's running; append everything else.

## Steps

1. When a correction, tweak, or new idea arrives while a task is
   `in_progress`, first check the exception in step 2. If it doesn't apply,
   do not stop the current task to act on it.
2. **Exception — does it invalidate the current step's premise?** If the
   message says the thing in progress is itself wrong right now (wrong
   file, wrong approach, "stop, that's broken") rather than a future
   preference or an addition, that is not a queue item — stop immediately,
   fix the premise, then resume. Everything else queues.
3. **Append, don't insert.** Add the correction as a new task via
   `TaskCreate`, ordered after the current `in_progress` task and after any
   tasks already queued ahead of it. Arrival order is the only ordering
   rule — size, ease, or how recently it arrived never bumps something to
   the front. Acknowledge it in one line ("queued — finishing the current
   step first") and keep working the current task.
4. **Finish the current task for real.** "Done" means it passes whatever
   verification that task already calls for (tests, a build, a manual
   check) — not just that you stopped typing. Mark it `completed` only
   then.
5. **Pull the next task strictly in arrival order.** Do not reorder the
   queue based on what seems more important now — if that reordering is
   genuinely warranted, that's a decision for the user to make explicitly
   (see Notes), not one to make silently.
6. **Repeat for every later arrival.** A correction that shows up while
   task #2 is running follows the same rule relative to task #2: append
   behind it, apply the step-2 exception check, keep going.
7. **Stop condition — the queue, not a task, defines "done."** Don't report
   finishing or go idle while any task in the tracker is still open. If a
   queued task turns out to need information only the user can give, mark
   it blocked, keep working the rest of the queue, and surface every
   blocked item together at the end instead of stalling on one answer.

## Examples

### GOOD vs BAD: a tweak arrives mid-edit

**BAD** — drops file A mid-edit to handle the new request, leaving file A
half-changed and the original task's state unclear:
> "Oh good idea — let me rename that variable everywhere right now"
> *(stops editing file A, starts the rename, file A never gets finished in
> the same pass)*

**GOOD** — queues it, finishes what's running:
> "Queued — finishing the current edit to file A first."
> *(file A edit completes and is verified, then the rename task starts)*

### GOOD vs BAD: a correction that's actually an exception

**BAD** — treats a live contradiction as a soft preference and queues it,
compounding the mistake by continuing the wrong work to completion:
> User: "no, stop — that's the wrong config file."
> Assistant: *(queues it, finishes editing the wrong file anyway)*

**GOOD** — recognizes the premise is broken right now and interrupts:
> User: "no, stop — that's the wrong config file."
> Assistant: *(stops immediately, confirms the right file, resumes there —
> nothing to queue, the current task's target just changed)*

## Notes

- A question ("why did you do X that way?") isn't a queue item — answer it
  inline; it doesn't change what's being built.
- An explicit override ("drop everything, X is urgent now") is the user
  exercising control over the queue, not a violation of this skill — follow
  it, and put the interrupted task back at the front of the queue to resume
  after.
- If context gets compressed mid-queue, the task tracker is the source of
  truth and survives it — but still name what's left outstanding the next
  time you check in, rather than assuming the user remembers the queue.
