"""Synthetic control-record fixtures only; these are not research evidence."""
import copy
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import check_workflow as workflow


class WorkflowChecks(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.repo = Path(self.temp.name) / "repo"
        subprocess.run(["git", "clone", "--quiet", "--no-hardlinks", str(ROOT), str(self.repo)],
                       check=True, capture_output=True)
        self.queue = copy.deepcopy(json.loads((ROOT / "workflow/tasks.json").read_text()))

    def git(self, *args):
        return subprocess.check_output([
            "git", "-C", str(self.repo), "-c", "user.name=ORA workflow test",
            "-c", "user.email=workflow-test@localhost", *args
        ]).decode().strip()

    def fixture_done(self):
        task = self.queue["tasks"][0]
        paths = ["test-fixture/output.txt", "test-fixture/check.log", "test-fixture/review.md"]
        for path in paths:
            target = self.repo / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text("SYNTHETIC VALIDATOR FIXTURE; NOT A RESEARCH RESULT.\n")
        self.git("add", "test-fixture")
        self.git("commit", "--quiet", "-m", "Create synthetic validator fixture")
        artifact = self.git("rev-parse", "HEAD")
        report = {
            "task_id": task["id"], "attempt": 1, "status": "done",
            "base_commit": workflow.BASELINE, "artifact_commit": artifact,
            "summary": "Synthetic control-record validation test, not research.",
            "outputs": [{"path": p, "sha256": hashlib.sha256((self.repo / p).read_bytes()).hexdigest()}
                        for p in paths],
            "checks": [{"command": "synthetic fixture: no scientific execution claimed",
                        "exit_code": 0, "log_path": paths[1]}],
            "acceptance": [{"id": c["id"], "result": "pass", "evidence": [paths[0]]}
                           for c in task["acceptance"]],
            "source_checks": [],
            "review": {"mode": "fresh_context", "verdict": "pass", "path": paths[2]},
            "limitations": ["Synthetic fixture tests record mechanics only."],
        }
        task.update(status="done", attempts=1, report="workflow/reports/test-fixture.json")
        self.save_report(report)
        return report

    def save_report(self, report):
        path = self.repo / "workflow/reports/test-fixture.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(report))

    def test_initial_queue_selects_baseline(self):
        tasks = workflow.validate(self.repo, self.queue)
        self.assertEqual(workflow.choose(tasks)["task_id"], "ORA-01")

    def test_dependency_cycle_is_rejected(self):
        self.queue["tasks"][0]["depends_on"] = ["ORA-02"]
        with self.assertRaisesRegex(workflow.Invalid, "cycle"):
            workflow.validate(self.repo, self.queue)

    def test_two_writers_are_rejected(self):
        for i in (0, 1):
            self.queue["tasks"][i].update(status="in_progress", attempts=1)
        with self.assertRaisesRegex(workflow.Invalid, "more than one"):
            workflow.validate(self.repo, self.queue)

    def test_premature_completion_is_rejected(self):
        self.queue["tasks"][1].update(status="done", attempts=1)
        with self.assertRaisesRegex(workflow.Invalid, "dependency is not done"):
            workflow.validate(self.repo, self.queue)

    def test_protected_manifest_cannot_be_rewritten(self):
        (self.repo / "docs/recovery_manifest.csv").write_text("rewritten inventory\n")
        with self.assertRaisesRegex(workflow.Invalid, "protected recovery"):
            workflow.validate(self.repo, self.queue)

    def test_valid_historical_report_survives_later_output_edit(self):
        self.fixture_done()
        self.assertEqual(workflow.choose(workflow.validate(self.repo, self.queue))["task_id"], "ORA-02")
        (self.repo / "test-fixture/output.txt").write_text("later version of a shared output\n")
        self.git("add", "test-fixture/output.txt")
        self.git("commit", "--quiet", "-m", "Change later output without rewriting history")
        workflow.validate(self.repo, self.queue)

    def test_wrong_artifact_hash_is_rejected(self):
        report = self.fixture_done()
        report["outputs"][0]["sha256"] = "0" * 64
        self.save_report(report)
        with self.assertRaisesRegex(workflow.Invalid, "hash mismatch"):
            workflow.validate(self.repo, self.queue)

    def test_failed_command_cannot_be_marked_done(self):
        report = self.fixture_done()
        report["checks"][0]["exit_code"] = 1
        self.save_report(report)
        with self.assertRaisesRegex(workflow.Invalid, "check failed"):
            workflow.validate(self.repo, self.queue)

    def test_self_review_cannot_be_labelled_separate(self):
        report = self.fixture_done()
        report["review"]["mode"] = "same_context"
        self.save_report(report)
        with self.assertRaisesRegex(workflow.Invalid, "separate passing review"):
            workflow.validate(self.repo, self.queue)

    def test_source_task_requires_source_check_records(self):
        self.fixture_done()
        self.queue["tasks"][0]["validation"] = "source"
        with self.assertRaisesRegex(workflow.Invalid, "no source/input validation"):
            workflow.validate(self.repo, self.queue)

    def test_blocked_source_does_not_prevent_independent_code_audit(self):
        self.fixture_done()
        task = self.queue["tasks"][1]
        task.update(status="blocked", attempts=1, report="workflow/reports/blocked-fixture.json",
                    blocker={"reason": "Synthetic inaccessible supplement", "resume_when": "Source becomes accessible"})
        (self.repo / task["report"]).write_text(json.dumps({
            "task_id": task["id"], "attempt": 1, "status": "blocked",
            "summary": "Synthetic missing-input record, not an actual access finding."
        }))
        tasks = workflow.validate(self.repo, self.queue)
        self.assertEqual(workflow.choose(tasks)["task_id"], "ORA-07")


if __name__ == "__main__":
    unittest.main()
