"""Rerun unmodified archived 01/03 in an isolated directory and compare basic estimands.

Requires pandas in addition to the scientific libraries. The main reviewed run does
not depend on this diagnostic. See the ORA-08 comparison log for tested versions.
"""
import csv
from importlib.metadata import version
from pathlib import Path
import os
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[2]
ARCHIVE = ROOT/"recovered/bondetti"


def keyed(path, key):
    with path.open(newline="") as f:
        rows = list(csv.DictReader(f))
    out = {row[key]:row for row in rows}
    assert len(out) == len(rows)
    return out


def main():
    out = Path(sys.argv[1])
    print(sys.version)
    print({pkg:version(pkg) for pkg in ["pandas","numpy","matplotlib","scipy"]})
    with TemporaryDirectory() as name:
        stage = Path(name)
        data = stage/"data"
        data.mkdir()
        for original, copy in [("treatments-1","treatments"),("precursor_ufa","precursor_ufa")]:
            shutil.copyfile(ARCHIVE/f"bondetti2021_{original}.csv", data/f"bondetti2021_{copy}.csv")
        shutil.copy(ARCHIVE/"apaa_common.py", stage)
        for script in ["01_pure_precursors.py","03_linear_mixture_null-2.py"]:
            shutil.copy(ARCHIVE/script, stage)
            proc = subprocess.run([sys.executable,script], cwd=stage, capture_output=True,
                                  env={**os.environ,"MPLCONFIGDIR":name}, text=True)
            if proc.returncode:
                raise RuntimeError(proc.stderr)
            print(script,"exit",proc.returncode)
        old = keyed(stage/"out/03_mixture_residuals.csv","food")
        new = keyed(out/"food_errors.csv","product")
        assert old.keys() == new.keys() and len(old)==39
        for key, legacy in [("M0","tvd"), ("row_mean","tvd_loomean"), ("NNLS_in_sample","tvd_freefit")]:
            delta = max(abs(float(new[n][key])-float(old[n][legacy])) for n in new)
            print(key,"maximum absolute difference on 39 keyed TVDs",delta)
            assert delta < 1e-9


if __name__ == "__main__":
    main()
