"""Stage unchanged, hash-matched inputs and run historical Bondetti data QA only."""
import hashlib
from importlib import metadata
import json
from pathlib import Path
import platform
import re
import shutil
import subprocess
import sys
import tempfile

from verify_recovery import ROOT, verify


def main():
    if not verify():
        return 1
    source = ROOT / "recovered/bondetti"
    # Names are staging aliases only; source bytes are never modified.
    mapping = {
        "00_data_QA-1.py": "00_data_QA.py",
        "apaa_common.py": "apaa_common.py",
        "MANIFEST.v1.0.txt": "data/MANIFEST.v1.0",
        "bondetti2021_field_samples.csv": "data/bondetti2021_field_samples.csv",
        "bondetti2021_isomers_long.csv": "data/bondetti2021_isomers_long.csv",
        "bondetti2021_precursor_ufa.csv": "data/bondetti2021_precursor_ufa.csv",
        "bondetti2021_treatments-1.csv": "data/bondetti2021_treatments.csv",
    }
    expected = {}
    for line in (source / "MANIFEST.v1.0.txt").read_text(encoding="utf-8").splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
        if match:
            expected[match[2]] = match[1]
    data_names = {Path(target).name for target in mapping.values() if target.endswith(".csv")}
    if set(expected) != data_names:
        raise ValueError("historical freeze must identify exactly the four staged CSVs")
    for original, target in mapping.items():
        if target.endswith(".csv"):
            digest = hashlib.sha256((source / original).read_bytes()).hexdigest()
            if digest != expected[Path(target).name]:
                raise ValueError(f"historical freeze mismatch: {original}")
    work = ROOT / "work"
    work.mkdir(exist_ok=True)
    stage = Path(tempfile.mkdtemp(prefix="bondetti-qa-", dir=work))
    hashes = []
    for original, target in mapping.items():
        destination = stage / target
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source / original, destination)
        hashes.append(f"{hashlib.sha256(destination.read_bytes()).hexdigest()}  {target}")
    (stage / "inputs.sha256").write_text("\n".join(hashes) + "\n", encoding="utf-8")
    packages = {}
    for name in ("numpy", "pandas", "python-dateutil", "pytz", "tzdata", "six"):
        try:
            packages[name] = metadata.version(name)
        except metadata.PackageNotFoundError:
            packages[name] = "not installed"
    environment = {"python": sys.version, "platform": platform.platform(), "packages": packages}
    (stage / "environment.json").write_text(json.dumps(environment, indent=2) + "\n", encoding="utf-8")
    print(f"Staged QA directory: {stage}", flush=True)
    completed = subprocess.run(
        [sys.executable, "00_data_QA.py"], cwd=stage,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
    )
    (stage / "qa.log").write_text(completed.stdout, encoding="utf-8")
    (stage / "run.json").write_text(json.dumps({
        "command": ["python", "00_data_QA.py"],
        "exit_code": completed.returncode,
        "scope": "historical data QA only; no scientific analysis or source validation",
        "staging_map": mapping,
    }, indent=2) + "\n", encoding="utf-8")
    print(completed.stdout, end="")
    return completed.returncode


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        sys.exit(1)
