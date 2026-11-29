"""Check recovered file identity, not scientific correctness (standard library)."""
import csv
import hashlib
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]


def verify(root=ROOT):
    errors = []
    manifest = root / "docs/recovery_manifest.csv"
    try:
        with manifest.open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))
        if not rows:
            raise ValueError("recovery manifest has no records")
        seen = set()
        for row in rows:
            relative = row["repository_path"]
            path = (root / relative).resolve()
            if not path.is_relative_to((root / "recovered").resolve()):
                errors.append(f"unsafe recovered path: {relative}")
                continue
            if relative in seen:
                errors.append(f"duplicate manifest path: {relative}")
            seen.add(relative)
            if not path.is_file():
                errors.append(f"missing: {relative}")
                continue
            content = path.read_bytes()
            if len(content) != int(row["size_bytes"]):
                errors.append(f"byte count changed: {relative}")
            if hashlib.sha256(content).hexdigest() != row["sha256"]:
                errors.append(f"SHA-256 changed: {relative}")
            if row["csv_data_rows"]:
                with path.open(encoding="utf-8-sig", newline="") as handle:
                    reader = csv.reader(handle)
                    next(reader)
                    count = sum(1 for _ in reader)
                if count != int(row["csv_data_rows"]):
                    errors.append(f"CSV row count changed: {relative}")
        actual = {
            p.relative_to(root).as_posix()
            for folder in ("bondetti", "network", "integration", "literature")
            for p in (root / "recovered" / folder).rglob("*") if p.is_file()
        }
        for extra in sorted(actual - seen):
            errors.append(f"unrecorded recovered file: {extra}")
    except (OSError, ValueError, KeyError, csv.Error, UnicodeError, StopIteration) as exc:
        errors.append(f"unreadable recovery inventory: {exc}")
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return False
    print(f"PASS: {len(rows)} recovered files match the recovery inventory.", flush=True)
    print("This checks recovered bytes and row counts, not sources or conclusions.", flush=True)
    return True


if __name__ == "__main__":
    sys.exit(0 if verify() else 1)
