"""Validate ORA task records; never adjudicate scientific truth or run a model."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys

from verify_recovery import verify

ROOT = Path(__file__).resolve().parents[1]
BASELINE = "c41c665288ef591b2dd0b7cadad17fd399db3752"
PROTECTED = (
    "recovered", "docs/recovery_manifest.csv", "docs/freeze_comparison.csv",
    "results/2026-10-24-recovery-qa",
)
STATES = {"pending", "in_progress", "review", "done", "blocked"}
VALIDATIONS = {"repository", "source", "analysis", "synthesis"}


class Invalid(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise Invalid(message)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def relative_path(value):
    require(nonempty(value), "missing artifact path")
    path = PurePosixPath(value)
    require(not path.is_absolute() and ".." not in path.parts
            and path.as_posix() == value and value != ".",
            f"invalid repository-relative path: {value}")
    return value


def git(root, *args):
    result = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, timeout=30
    )
    require(result.returncode == 0,
            "Git check failed: " + " ".join(args) + ": "
            + result.stderr.decode(errors="replace").strip())
    return result.stdout


def commit(root, value):
    require(isinstance(value, str) and re.fullmatch(r"[0-9a-f]{40}", value),
            f"expected full commit SHA: {value}")
    require(git(root, "cat-file", "-t", value).strip() == b"commit",
            f"not a commit: {value}")
    return value


def read_json(root, path):
    relative_path(path)
    target = (root / path).resolve()
    require(target.is_relative_to(root.resolve()), "record path escapes repository")
    return json.loads(target.read_text(encoding="utf-8"))


def validate_report(root, task):
    label = task["id"]
    report = read_json(root, task["report"])
    require(isinstance(report, dict), f"{label}: report must be an object")
    for field, expected in [("task_id", label), ("attempt", task["attempts"]),
                            ("status", task["status"])]:
        require(report.get(field) == expected, f"{label}: report {field} mismatch")
    require(nonempty(report.get("summary")), f"{label}: missing outcome summary")
    if task["status"] == "blocked":
        return
    base = commit(root, report.get("base_commit"))
    artifact = commit(root, report.get("artifact_commit"))
    git(root, "merge-base", "--is-ancestor", BASELINE, base)
    git(root, "merge-base", "--is-ancestor", base, artifact)
    git(root, "merge-base", "--is-ancestor", artifact, "HEAD")
    require(not git(root, "diff", "--name-only", BASELINE, artifact, "--", *PROTECTED),
            f"{label}: artifact changed protected recovery files")

    outputs = report.get("outputs")
    require(isinstance(outputs, list) and outputs, f"{label}: missing outputs")
    paths = set()
    for output in outputs:
        require(isinstance(output, dict), f"{label}: malformed output")
        path = relative_path(output.get("path"))
        require(path not in paths, f"{label}: duplicate output {path}")
        paths.add(path)
        sha = output.get("sha256")
        require(isinstance(sha, str) and re.fullmatch(r"[0-9a-f]{64}", sha),
                f"{label}: invalid SHA-256 for {path}")
        content = git(root, "show", f"{artifact}:{path}")
        require(hashlib.sha256(content).hexdigest() == sha,
                f"{label}: artifact hash mismatch for {path}")

    checks = report.get("checks")
    require(isinstance(checks, list) and checks, f"{label}: missing actual checks")
    for check in checks:
        require(isinstance(check, dict) and nonempty(check.get("command")),
                f"{label}: missing check command")
        require(type(check.get("exit_code")) is int and check["exit_code"] == 0,
                f"{label}: required check failed or was not run")
        require(check.get("log_path") in paths, f"{label}: check log is not a hashed output")

    acceptance = report.get("acceptance")
    require(isinstance(acceptance, list), f"{label}: missing acceptance decisions")
    expected = {item["id"] for item in task["acceptance"]}
    require(all(isinstance(item, dict) for item in acceptance),
            f"{label}: malformed acceptance decision")
    actual = [item.get("id") for item in acceptance]
    require(len(actual) == len(expected) and set(actual) == expected,
            f"{label}: acceptance criteria missing, duplicated or changed")
    for item in acceptance:
        require(item.get("result") == "pass", f"{label}: acceptance criterion did not pass")
        evidence = item.get("evidence")
        require(isinstance(evidence, list) and evidence,
                f"{label}: acceptance decision has no artifact evidence")
        require(all(isinstance(p, str) and p.split("#", 1)[0] in paths for p in evidence),
                f"{label}: criterion points outside recorded outputs")

    review = report.get("review")
    require(isinstance(review, dict) and review.get("mode") in {"fresh_context", "human"}
            and review.get("verdict") == "pass" and review.get("path") in paths,
            f"{label}: separate passing review is missing")
    sources = report.get("source_checks")
    require(isinstance(sources, list), f"{label}: source_checks must be a list")
    if task["validation"] != "repository":
        require(sources, f"{label}: no source/input validation recorded")
    for source in sources:
        require(isinstance(source, dict) and all(nonempty(source.get(k)) for k in
                ("claim", "source", "locator", "assessment")),
                f"{label}: incomplete source/input check")
    require(isinstance(report.get("limitations"), list)
            and all(nonempty(s) for s in report["limitations"]),
            f"{label}: limitations must be a list of statements")


def validate(root, queue):
    require(isinstance(queue, dict) and queue.get("schema_version") == 1,
            "unsupported queue schema")
    require(queue.get("baseline_commit") == BASELINE, "scaffold baseline was changed")
    commit(root, BASELINE)
    git(root, "merge-base", "--is-ancestor", BASELINE, "HEAD")
    require(not git(root, "diff", "--name-only", BASELINE, "--", *PROTECTED),
            "protected recovery files differ from the scaffold baseline")
    require(not git(root, "ls-files", "--others", "--exclude-standard", "--", *PROTECTED),
            "unrecorded files were added inside protected recovery paths")

    limits = queue.get("limits")
    require(isinstance(limits, dict), "missing run limits")
    for key in ("max_completed_tasks_per_run", "advisory_minutes_per_run", "max_attempts_per_task"):
        require(type(limits.get(key)) is int and limits[key] > 0, f"invalid limit: {key}")
    tasks = queue.get("tasks")
    require(isinstance(tasks, list) and tasks, "empty task queue")
    by_id = {}
    for task in tasks:
        require(isinstance(task, dict), "task must be an object")
        label = task.get("id")
        require(isinstance(label, str) and re.fullmatch(r"ORA-[0-9]{2,}", label),
                f"invalid task ID: {label}")
        require(label not in by_id, f"duplicate task ID: {label}")
        by_id[label] = task
        require(nonempty(task.get("title")), f"{label}: missing title")
        require(task.get("status") in STATES, f"{label}: invalid state")
        require(task.get("validation") in VALIDATIONS, f"{label}: invalid validation class")
        n = task.get("attempts")
        require(type(n) is int and 0 <= n <= limits["max_attempts_per_task"],
                f"{label}: invalid attempt count")
        require(task["status"] == "pending" or n > 0, f"{label}: attempt was not recorded")
        deps = task.get("depends_on")
        require(isinstance(deps, list) and all(isinstance(d, str) for d in deps)
                and len(deps) == len(set(deps)), f"{label}: invalid dependencies")
        criteria = task.get("acceptance")
        require(isinstance(criteria, list) and criteria
                and all(isinstance(c, dict) and nonempty(c.get("id"))
                        and nonempty(c.get("description")) for c in criteria),
                f"{label}: missing acceptance criteria")
        require(len({c["id"] for c in criteria}) == len(criteria),
                f"{label}: duplicate acceptance IDs")

    active = [t for t in tasks if t["status"] in {"in_progress", "review"}]
    require(len(active) <= 1, "more than one task is active; use one writing worker")
    visiting, visited = set(), set()

    def visit(label):
        require(label in by_id, f"unknown dependency: {label}")
        require(label not in visiting, f"dependency cycle at {label}")
        if label in visited:
            return
        visiting.add(label)
        for dep in by_id[label]["depends_on"]:
            visit(dep)
        visiting.remove(label)
        visited.add(label)

    reports = set()
    for task in tasks:
        label, status = task["id"], task["status"]
        visit(label)
        if status in {"in_progress", "review", "done"}:
            require(all(by_id[d]["status"] == "done" for d in task["depends_on"]),
                    f"{label}: a dependency is not done")
        if status == "blocked":
            blocker = task.get("blocker")
            require(isinstance(blocker, dict) and nonempty(blocker.get("reason"))
                    and nonempty(blocker.get("resume_when")), f"{label}: incomplete blocker")
        else:
            require(task.get("blocker") is None, f"{label}: stale blocker on non-blocked task")
        if status in {"done", "blocked"}:
            path = relative_path(task.get("report"))
            require(path not in reports, f"{label}: report reused by another task")
            reports.add(path)
            validate_report(root, task)
        else:
            require(task.get("report") is None, f"{label}: accepted report attached to open task")
    return tasks


def choose(tasks):
    for task in tasks:
        if task["status"] in {"in_progress", "review"}:
            action = "REVIEW" if task["status"] == "review" else "RESUME"
            return {"action": action, "task_id": task["id"], "title": task["title"]}
    done = {t["id"] for t in tasks if t["status"] == "done"}
    for task in tasks:
        if task["status"] == "pending" and set(task["depends_on"]) <= done:
            return {"action": "START", "task_id": task["id"], "title": task["title"]}
    return {"action": "COMPLETE" if len(done) == len(tasks) else "BLOCKED",
            "remaining": [t["id"] for t in tasks if t["status"] != "done"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("check", "next", "status"), nargs="?", default="check")
    args = parser.parse_args()
    try:
        queue = read_json(ROOT, "workflow/tasks.json")
        tasks = validate(ROOT, queue)
        if args.command == "next":
            print(json.dumps(choose(tasks), indent=2))
        elif args.command == "status":
            for task in tasks:
                print(f"{task['id']} {task['status']:12} {task['title']}")
        else:
            require(verify(ROOT), "recovery inventory failed")
            print(f"PASS: {len(tasks)} task records are structurally consistent.")
            print("This does not validate scientific findings or establish that a review actually occurred.")
    except (Invalid, OSError, ValueError, TypeError, KeyError, subprocess.TimeoutExpired) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
