#!/usr/bin/env bash
# Regenerate figures and their numerical inputs using the reviewed environment.
set -euo pipefail
root=$(cd "$(dirname "$0")/../.." && pwd)
output=$(realpath -m "${1:?supply a new output directory}")
mkdir "$output"
export XDG_CACHE_HOME="$output/cache"
export MPLCONFIGDIR="$output/cache/matplotlib"
export LC_ALL=C
cd "$root"

python analysis/reviewed/check_numerics.py
python analysis/reviewed/run.py --root . --out "$output/bondetti"
(
    cd "$output/bondetti"
    sha256sum -c "$root/results/2026-12-01-bondetti-reviewed/outputs.sha256"
    sha256sum *.csv > outputs.sha256
)
python analysis/reviewed/findings.py --run "$output/bondetti" --out "$output/food-figure"
(
    cd "$output/food-figure"
    sha256sum -c "$root/results/2026-12-01-bondetti-robustness/outputs.sha256"
)
python analysis/network/scoped.py --out "$output/network"
for file in ring-network.dot ring-network.svg; do
    cmp "$output/network/$file" "results/2026-12-01-ring-network/$file"
    echo "$file: identical"
done
