# A bounded research loop for Codex

This implements the repository-side part of a durable agent workflow: a queue,
instructions, checkpoints and acceptance records. It is not a running service.
No recurring schedule, cloud worker or continuous overnight execution is enabled
by these files. A Codex session, Goal or external launcher must actually run the
handoff. Authentication, network access and persistence belong to that host.

## The five components in ORA

| Component | Minimal implementation |
| --- | --- |
| Inbox | Ordered tasks and dependencies in `workflow/tasks.json`. A user request may add a bounded task with acceptance criteria. |
| Timers | Optional scheduling by the chosen host. No timer is installed here. |
| Memory | Git-tracked task state, `workflow/progress.md`, task reports, source records and versioned outputs. |
| Permissions | Existing Codex/GitHub access and the scope in `AGENTS.md`. The queue does not grant credentials or broader authority. |
| Outbox | A concise end-of-run summary plus pushed branch/commit links. No email or messaging service is configured. |

One writing worker owns the branch at a time. Reviews may use another context,
but reviewers read the candidate and return findings rather than editing the
same files. The helper detects multiple active queue entries; it is **not** a
distributed lock. Configure concurrency as one in any future external launcher.

## Each cycle

Load the actual repository and the relevant task. Select or resume one job.
Inspect the inputs, perform the work, then run two different checks:

1. **Repository check:** unchanged recovery archive, correct IDs/joins/units,
   declared dependencies, actual execution logs, deterministic outputs where
   expected, and a diff confined to the task.
2. **Scientific check:** direct source locations, faithful transcription,
   experimental-unit independence, defensible transformations and inferences,
   and explicit competing explanations or contrary evidence.

Obtain separate review, repair bounded failures, commit the evidence, update
the queue, then select the next eligible job. A mechanical pass does not replace
the scientific check. A reviewer can also be mistaken: preserve the evidence
so the author or another researcher can examine it.

## State and selection

`pending` means not started; dependency order determines readiness.
`in_progress` means one active worker; `review` awaits a separate review.
`done` requires an accepted report. `blocked` records a reason and a concrete
`resume_when` condition. Blocked tasks do not satisfy dependencies.

`python scripts/check_workflow.py next` prints `START`, `RESUME`, `REVIEW`,
`BLOCKED` or `COMPLETE`; it changes no files and invokes no model. It validates
the queue before selecting work. `check` validates the records and immutable
archive. `status` gives a compact queue view. Python 3.10+ and Git suffice.

Select tasks in queue order among those with satisfied dependencies. Skip a
blocked dependency chain and work on eligible independent tasks, such as code
inspection or network inventory. Never reorder work to evade a failed gate.
Do not mark a source audit complete simply because the source is inaccessible.

Update `workflow/progress.md` at the first run. Record active task and attempt,
base commit, input paths/hashes, work completed, checks still needed, checkpoint
commit and exact next action. Update it between small batches; a 657-row table
can span several sessions without being marked done. Resume the same attempt
after a normal budget pause; increment attempts only for a new failed/repaired
attempt. After two failed attempts, block and describe the unresolved cause.

The task cards define required scope. Missing evidence may yield an explicitly
limited result when the card permits that; it must not be silently treated as
passing a stricter criterion. Amend criteria transparently in a separate reviewed
change if the research scope truly changes. Do not lower them to obtain a pass.

## Review brief

Give a fresh reviewer the task ID/card, base commit, candidate diff, output
paths, actual command logs, source manifest and exact source locators. Ask it:

> Independently inspect the candidate against every acceptance criterion.
> Read the cited primary passages and decisive source values yourself where
> access permits; do not accept the worker's summary as evidence. Recalculate
> critical transformations and inspect joins, exclusions, zeros, units,
> denominators and replicate structure. Check contradictory evidence and the
> scope of any negative claim. Rerun the meaningful available checks. Return
> pass, changes_requested or blocked, listing each criterion, evidence, files,
> commands actually run, and unresolved limitations. Do not edit shared files.

Store the review under `workflow/reviews/`. Its first lines identify the task,
attempt, review mode (`fresh_context` or `human`), verdict, baseline commit and
the hashes of the candidate outputs it reviewed. Re-review any subsequent
changes to those outputs. Fresh-context agent review is not independent
experimental replication or journal peer review. If it is unavailable, leave
the task at `review`; the next Codex session can perform that review before
starting another task.

## Commit protocol and failure recovery

1. At entry inspect Git status, current upstream and any existing checkpoint.
   Use a dedicated research branch from the current default branch. For a
   later run reuse that branch; never create a second writer for the same queue.
2. Commit the claim/checkpoint before substantive work. Use small commits or
   checkpoint notes within a long task; this also makes a restart deduplicable.
3. After review, commit outputs, source/audit notes, real logs and review. This
   is the `artifact_commit` used by the final report. It must descend from the
   task's `base_commit` and the scaffold baseline.
4. Hash the accepted outputs. Write the final report and set `done`. Run the
   checker, then commit these control records. The two commits avoid a circular
   reference to the commit containing its own hash.
5. Push normally through the authorised connection. A failed push does not
   invalidate science or justify redoing it: record the local commit and the
   delivery blocker. If the upstream changed, reconcile rather than force push.

Reports are checked against their historical artifact commits. Later legitimate
changes to a shared table therefore do not retroactively corrupt an old report.
However, a changed upstream scientific input requires reassessment of its
dependent results: retain old reports, reopen affected tasks, and explain the
invalidation. A previous `done` is not a permanent guarantee about later data.

Never leave a completed scientific task without its acceptance report. If a
session ends between the artifact and control commits, recover the existing
artifact commit and finish the record; do not rerun the job blindly. If the
archive or a prior acceptance record fails verification, stop the run and
investigate before doing further research.

## Starting and running while away

Open a full-history ORA checkout in a Codex environment with Git and Python, an authorised GitHub
connection, and source access. Paste `docs/codex-handoff.md`. For a configured
CLI, the corresponding one-invocation command is:

```sh
codex --search exec --sandbox workspace-write - < docs/codex-handoff.md
```

This uses the installed client's existing account and approval settings. It
does not install dependencies, grant internet access, authenticate Git, or
arrange a later wake-up. A denied operation becomes a recorded blocker.
Do not add sandbox-bypass flags to make the research loop proceed.

A longer-lived Goal may continue the same instruction-driven loop while the
host is running. For recurrent or crash-restarted execution, configure a host
separately: one worker, durable checkout/checkpoints, explicit time/usage limits,
and the same handoff each invocation. No deployment target or schedule has been
selected for ORA. The queue's 45-minute/3-task limits are advisory until an
external runner enforces them; there is no hidden spending limit in this repo.

Implementation references, checked 29 November 2026:
- [Codex guidance files](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
- [Long-running work](https://learn.chatgpt.com/docs/long-running-work)
- Installed `codex exec --help` confirms stdin prompts and sandbox selection.

The supplied infographic is treated as a design inspiration; its vendor labels
and product claims are not evidence for Codex capabilities.
