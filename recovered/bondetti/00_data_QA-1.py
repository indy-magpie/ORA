# -*- coding: utf-8 -*-
"""00_data_QA - rerun this whenever the dataset changes.

Exits non-zero if any FAIL check trips, so it can sit in a pre-commit hook or CI.
WARN checks record known properties of the source that are not defects.
"""
import sys
import numpy as np
import pandas as pd
import apaa_common as ac

RESULTS = []


def check(name, ok, detail="", level="FAIL"):
    RESULTS.append(dict(check=name, status="PASS" if ok else level, detail=detail))
    print(f"  [{'PASS' if ok else level}] {name}" + (f" :: {detail}" if detail and not ok else ""))
    return ok


ac.banner("00  DATA QA")
tr = ac.load("treatments")
fs = ac.load("field_samples")
il = ac.load("isomers_long")
uf = ac.load("precursor_ufa")
print(f"loaded  treatments={len(tr)}  field={len(fs)}  isomers_long={len(il)}  ufa={len(uf)}")

# ---------------------------------------------------------------- identifiers
check("treatment_id unique", tr.treatment_id.is_unique,
      f"{tr.treatment_id.duplicated().sum()} duplicates")
check("sample_id unique", fs.sample_id.is_unique,
      f"{fs.sample_id.duplicated().sum()} duplicates")
check("precursor_ufa product unique", uf["product"].is_unique)

# ------------------------------------------------------------- value vocabulary
_, junk_tr = ac.numeric(tr, ac.ISOMERS + ["E_over_H", "APAA_C20_over_C18", "UFA_C20_over_C18"])
_, junk_fs = ac.numeric(fs, ac.ISOMERS + ["E_over_H", "APAA_C20_over_C18"])
check("no unrecognised strings in treatment value columns", not junk_tr, str(junk_tr))
check("no unrecognised strings in field value columns", not junk_fs, str(junk_fs))

for col, allowed in [("ceramic", {"yes", "no"}),
                     ("atmosphere", {"nitrogen (sealed)", "air (open tube)"}),
                     ("APAA_C18_detected", {"yes", "no", "uncertain", "NOT_REPORTED"}),
                     ("APAA_C20_detected", {"yes", "no", "uncertain", "NOT_REPORTED"}),
                     ("source_in_paper", {"Table S1A", "Table S1B"})]:
    bad = sorted(set(tr[col]) - allowed)
    check(f"treatments.{col} vocabulary", not bad, f"unexpected {bad}")

bad = sorted(set(fs.APAA_C18_detected) - {"yes", "no", "uncertain", "NOT_REPORTED"})
check("field.APAA_C18_detected vocabulary", not bad, f"unexpected {bad}")

# ------------------------------------------------------- 9-isomer completeness
def completeness(df, label, idcol):
    d, _ = ac.numeric(df, ac.ISOMERS)
    n = d[ac.ISOMERS].notna().sum(axis=1)
    partial = d.loc[n.between(1, 8), idcol].tolist()
    check(f"{label}: no partial isomer vectors (all-9 or none)", not partial, f"partial: {partial}")
    return d, n


dtr, ntr = completeness(tr, "treatments", "treatment_id")
dfs, nfs = completeness(fs, "field_samples", "sample_id")

# ------------------------------------------------------------- closure to 100
def closure(d, n, label, idcol, tol=1.5):
    full = d[n == 9]
    s = full[ac.ISOMERS].sum(axis=1)
    off = full.loc[(s - 100).abs() > tol, idcol].tolist()
    check(f"{label}: complete compositions sum to 100 +/- {tol}", not off, f"off: {off}")
    if len(s):
        print(f"        sum range {s.min():.1f} to {s.max():.1f} (n={len(s)})")
    return s


closure(dtr, ntr, "treatments", "treatment_id")
closure(dfs, nfs, "field_samples", "sample_id")

# ------------------------------------------------- internal logical consistency
cer_no = tr[tr.ceramic == "no"]
check("ceramic=no implies ceramic_powder_mg=0",
      (cer_no.ceramic_powder_mg.astype(float) == 0).all(),
      f"{(cer_no.ceramic_powder_mg.astype(float) != 0).sum()} rows")
check("ceramic=yes implies ceramic_powder_mg>0",
      (tr[tr.ceramic == "yes"].ceramic_powder_mg.astype(float) > 0).all())

nodet = dtr[(tr.APAA_C18_detected == "no")]
check("APAA_C18_detected=no implies no isomer values",
      nodet[ac.ISOMERS].isna().all().all(),
      "isomer values present on a non-detection row")

det_yes = tr[(tr.APAA_C18_detected == "yes")]
missing_iso = det_yes.loc[dtr.loc[det_yes.index, ac.ISOMERS].isna().any(axis=1), "treatment_id"]
check("detection=yes without isomer data is confined to the without-powder arm",
      set(tr.loc[missing_iso.index, "ceramic"]) <= {"no"},
      f"{len(missing_iso)} rows lack isomers")
print(f"        {len(missing_iso)} detection-positive rows carry no distribution "
      f"(all ceramic={sorted(set(tr.loc[missing_iso.index,'ceramic']))})")

# recompute E/H from the parts rather than trusting the stored value
ehsrc, _ = ac.numeric(tr, ["E_over_H"])
eh = dtr.E.div(dtr.H)
stored = ehsrc.E_over_H
d = (eh - stored).abs()
check("stored E_over_H reproduces E/H", (d.dropna() < 0.005).all(), f"max dev {d.max():.4f}")

# ------------------------------------------------------------------ joins
foods = tr[tr.source_in_paper == "Table S1B"]
missing = sorted(set(foods.precursor_feedstock) - set(uf["product"]))
orphan = sorted(set(uf["product"]) - set(foods.precursor_feedstock))
check("every S1B foodstuff joins to the Table S3 precursor table", not missing, f"unmatched {missing}")
check("no orphan rows in Table S3", not orphan, f"orphans {orphan}")

ids = set(tr.treatment_id) | set(fs.sample_id)
check("isomers_long record_ids all resolve", set(il.record_id) <= ids,
      f"unresolved {sorted(set(il.record_id) - ids)[:5]}")
counts = il.groupby("record_id").isomer.nunique()
check("isomers_long has 9 parts per record", (counts == 9).all(),
      f"{(counts != 9).sum()} records with != 9")
n_wide = int((ntr == 9).sum() + (nfs == 9).sum())
check("isomers_long row count matches wide", len(il) == 9 * n_wide,
      f"long={len(il)} expected={9 * n_wide}")

# -------------------------------------------------------- Table S3 own closure
u, _ = ac.numeric(uf, ["pct_C18_1", "pct_C18_2", "pct_C18_3"])
s3 = u[["pct_C18_1", "pct_C18_2", "pct_C18_3"]].sum(axis=1)
check("Table S3 rows sum to 100 +/- 1", ((s3 - 100).abs() <= 1).all(),
      f"{((s3 - 100).abs() > 1).sum()} rows outside; "
      f"worst: {u.loc[(s3 - 100).abs().idxmax(), 'product']} = {s3.max() if s3.max()>100 else s3.min():.1f}",
      level="WARN")
print(f"        S3 sum range {s3.min():.1f} to {s3.max():.1f}; "
      f"below 99: {u.loc[s3 < 99, 'product'].tolist()}")

# ------------------------------------------------------------------- provenance
check("every treatment row carries a source table", (tr.source_in_paper.str.len() > 0).all())
check("every field row carries a source table", (fs.source_in_paper.str.len() > 0).all())

# ----------------------------------------------------------------- v1.0 freeze
import hashlib
man = ac.HERE / "data" / "MANIFEST.v1.0"
if man.exists():
    want = {}
    for line in man.read_text().splitlines():
        if line and not line.startswith("#") and "  " in line and ":" not in line.split("  ")[0]:
            h, n = line.split("  ", 1)
            want[n.strip()] = h
    drift = []
    for n, h in want.items():
        p = ac.HERE / "data" / n
        got = hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else "MISSING"
        if got != h:
            drift.append(n)
    check("source CSVs match the v1.0 freeze manifest", not drift,
          f"changed: {drift}. If this is a deliberate transcription fix, correct the "
          f"source, re-run the freeze, and bump the version. Analytical changes belong "
          f"in scripts, not in data/.")
else:
    check("v1.0 freeze manifest present", False, "data/MANIFEST.v1.0 missing", level="WARN")

# ---------------------------------------------------------------------- report
rep = pd.DataFrame(RESULTS)
rep.to_csv(ac.OUT / "00_qa_report.csv", index=False)
n_fail = int((rep.status == "FAIL").sum())
n_warn = int((rep.status == "WARN").sum())
print(f"\n{len(rep)} checks: {int((rep.status=='PASS').sum())} pass, {n_fail} fail, {n_warn} warn")
print(f"  report -> {(ac.OUT / '00_qa_report.csv').name}")
sys.exit(1 if n_fail else 0)
