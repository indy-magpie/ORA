# Paste into Codex with indy-magpie/ORA attached

Carry out the ORA research queue as a bounded, restartable sequence of tasks.
The goal is a source-checked Bondetti reanalysis and an evidence-linked APAA
mechanism audit suitable for a small computational archaeology paper.

1. Read `AGENTS.md`, `docs/codex-loop.md`, `workflow/tasks.json` and the card for
   the selected task in `docs/codex-tasks.md`. Inspect the current branch, diff,
   upstream and relevant files; do not rely on previous chat summaries.
2. Work on one research branch, preserving existing changes. Run
   `python scripts/verify_recovery.py` and
   `python scripts/check_workflow.py next`. Resume an active task first;
   otherwise select the first pending task whose dependencies are done.
3. Set the task to `in_progress`, record its attempt and baseline commit, and
   checkpoint the queue. Do the bounded work in its task card. Reuse recovered
   artifacts; consult primary sources for scientific claims. Save exact source
   locators and document unavailable inputs without filling them by inference.
4. Check the changed files against the repository, the task's acceptance criteria
   and the source evidence. Run actual commands and save actual logs. A result
   may contradict an earlier interpretation or remain scientifically uncertain.
5. Set `review` and obtain a separate review using the reviewer brief in
   `docs/codex-loop.md`. Use a fresh agent context when supported; otherwise
   leave a review handoff. Do not treat a second paragraph of your own reasoning
   as an independent review. Correct issues and repeat the relevant checks.
6. Commit the checked artifacts, logs and review. Write the report described in
   `workflow/reports/README.md`, referencing that artifact commit. Only mark the
   task `done` when all acceptance criteria pass and review has passed. Run
   `python scripts/check_workflow.py check`, then commit the report and queue.
   Push the research branch if authorised access is available; retain the local
   commit and record any delivery failure otherwise.
7. Continue automatically to the next eligible task within this invocation's
   budget: at most 3 completed tasks, about 45 minutes, and 2 attempts per task
   before escalation. Checkpoint incomplete work before stopping. These limits
   are instructions; an external runner must enforce hard time or cost limits.

If a required source, permission or decision is unavailable, record a precise
blocker and the condition needed to resume. Move to an independent eligible task
without repeatedly retrying the same blocked request. Stop when the budget is
reached, review is pending, no eligible work remains, or an integrity check fails.

At the end report: tasks completed, branch and commit, files/results produced,
checks actually run, review status, blockers and the next eligible task. Distinguish
successful execution, reproduced numbers and source-supported conclusions.
Do not start a scheduler, launch unbounded recursive agents or claim background
work will continue after the session ends.
