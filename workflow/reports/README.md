# Task acceptance records

No research task has been completed by adding this workflow. The queue starts
pending. Add real reports only after doing the work; never copy illustrative
values into a scientific record.

For a done task, write `workflow/reports/<task-id>-attempt-<n>.json` with:

| Field | Required content |
| --- | --- |
| `task_id`, `attempt`, `status` | Match the queue; status is `done` or `blocked`. |
| `base_commit` | Full Git commit at the start of that task attempt. |
| `artifact_commit` | Full later commit containing outputs, real logs and review, before this report/queue update. |
| `summary` | Outcome and scope, including negative or inconclusive findings. |
| `outputs` | Non-empty list of `{path, sha256}` for files in `artifact_commit`, including logs and the review note. Paths are repository-relative. |
| `checks` | Non-empty list of `{command, exit_code, log_path}` recording checks actually executed. Logs must appear in outputs. For a done task all required checks must exit 0. Record unresolved warnings separately. |
| `acceptance` | One `{id, result, evidence}` for every criterion ID in the queue, all `pass` for done. `evidence` is a non-empty list of output paths, optionally with `#` locators. |
| `source_checks` | For source/analysis/synthesis tasks, a non-empty list of `{claim, source, locator, assessment}`. Use REF IDs or exact input artifact paths. Explain primary/secondary access, contrary evidence and any uncertainty; do not use a DOI alone as the locator. Repository-only tasks may use an empty list. |
| `review` | `{mode, verdict, path}` with mode `fresh_context` or `human`, verdict `pass`, and the hashed review note in outputs. Describe actual review and its limits in the note. |
| `limitations` | List of unresolved scientific limitations, even when the task is done. Empty is allowed only when justified by the narrow task scope. |

For `blocked`, the report needs matching task/attempt/status and a non-empty
summary. The queue's `blocker` must contain `reason` and `resume_when`. Preserve
search records, partial outputs and checkpoints as available; do not invent
an artifact commit or a passed review to satisfy the done-report schema.

The checker validates structure, declared criteria, ancestry, artifact hashes
and the protected recovery files. It does not execute command strings from a
report or determine whether the records are honest, the reviewer was truly
independent, the cited paper says what is claimed, or the analysis is sound.
Those are explicit duties of the worker, reviewer and author.
