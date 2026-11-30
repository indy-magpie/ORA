"""Compare the 12 integration freeze entries with content available to this checkout."""
import csv
import hashlib
from pathlib import Path
import re
import subprocess
from collections import defaultdict


def git(*args):
    return subprocess.check_output(["git", *args])


root = Path("recovered/integration")
entries = re.findall(
    r"^([a-f0-9]{64})  (.+)$", (root / "MANIFEST.txt").read_text(), re.MULTILINE
)
if len(entries) != 12:
    raise ValueError("Expected twelve integration manifest entries")

locations = defaultdict(list)
for line in git("rev-list", "--objects", "--all").decode().splitlines():
    oid, _, path = line.partition(" ")
    if path and git("cat-file", "-t", oid).strip() == b"blob":
        digest = hashlib.sha256(git("cat-file", "blob", oid)).hexdigest()
        locations[digest].append(path)

for directory in ("/workspace/library-files", "/workspace/shared", "/workspace/scratch"):
    for path in Path(directory).rglob("*"):
        if path.is_file():
            with path.open("rb") as stream:
                digest = hashlib.file_digest(stream, "sha256").hexdigest()
            locations[digest].append(str(path))

output = Path("data/audit/ORA-12-freeze-comparison.csv")
with output.open("w", newline="") as stream:
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(["expected_filename", "freeze_sha256", "same_name_sha256",
                     "exact_content_locations", "assessment"])
    for digest, name in entries:
        current = root / name
        same_name = hashlib.sha256(current.read_bytes()).hexdigest() if current.exists() else ""
        matches = locations[digest]
        if matches:
            assessment = "match"
        elif same_name:
            assessment = "different available bytes"
        else:
            assessment = "absent from searched content"
        writer.writerow([name, digest, same_name, " | ".join(matches), assessment])
        print(name, assessment, *matches)
