"""Read the accepted source audits and verify the raw-to-reviewed joins."""
import csv
from decimal import Decimal
import hashlib
from pathlib import Path
import numpy as np

LETTERS = "ABCDEFGHI"
ORDER = ("C18:1", "C18:2", "α-C18:3")
MISSING = {"NOT_APPLICABLE", "NOT_OBTAINABLE", "NOT_IN_SUPPLEMENT"}


def read(path):
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def index(rows, fields):
    result = {}
    for row in rows:
        key = tuple(row[f] for f in fields)
        if key in result:
            raise ValueError(f"Duplicate key {key}")
        result[key] = row
    return result


def check_inputs(root):
    for line in (root / "analysis/reviewed/inputs.sha256").read_text().splitlines():
        expected, path = line.split(maxsplit=1)
        if hashlib.sha256((root / path).read_bytes()).hexdigest() != expected:
            raise ValueError(f"Input digest mismatch: {path}")


def load(root):
    check_inputs(root)
    archived = root / "recovered/bondetti"
    audit = root / "data/audit"
    treatments = read(archived / "bondetti2021_treatments-1.csv")
    fields = read(archived / "bondetti2021_field_samples.csv")
    source = index(read(audit / "ORA-05-isomer-cells.csv"), ("record_type", "record_id", "isomer"))
    long = index(read(archived / "bondetti2021_isomers_long.csv"), ("record_type", "record_id", "isomer"))
    if source.keys() != long.keys():
        raise ValueError("Isomer key mismatch")
    profiles = {}
    seen = set()
    for kind, rows, keycol in [("field_sample", fields, "sample_id"),
                               ("laboratory_treatment", treatments, "treatment_id")]:
        index(rows, (keycol,))
        for r in rows:
            values = []
            for letter in LETTERS:
                key = kind, r[keycol], letter
                if r[letter] in MISSING:
                    continue
                cell = source[key]
                value = Decimal(cell["reported_pct"])
                if (cell["assessment"] != "match" or value != Decimal(r[letter])
                        or value != Decimal(long[key]["percent_of_APAA_C18"])):
                    raise ValueError(f"Conflicting isomer cell {key}")
                values.append(float(value))
                seen.add(key)
            if values:
                if len(values) != 9 or abs(sum(values) - 100) > 0.450001:
                    raise ValueError(f"Incomplete or nonclosing profile {r[keycol]}")
                profiles[kind, r[keycol]] = np.array(values)
    if seen != source.keys():
        raise ValueError("Unmatched wide/long cells")

    tr_cells = index(read(audit / "ORA-04-treatment-cells.csv"), ("treatment_id", "field"))
    field_cells = index(read(audit / "ORA-06-field-cells.csv"), ("sample_id", "field"))
    for cells, records, keycol in [(tr_cells, treatments, "treatment_id"), (field_cells, fields, "sample_id")]:
        records_by_id = index(records, (keycol,))
        for (rid, field), cell in cells.items():
            if records_by_id[rid,][field] != cell["legacy_value"] or cell["assessment"] == "discrepancy":
                raise ValueError(f"Unresolved audit difference at {rid} {field}")

    precursor = index(read(archived / "bondetti2021_precursor_ufa.csv"), ("product",))
    s3 = index(read(audit / "ORA-03-precursor-cells.csv"), ("product", "field"))
    foods = sorted((r for r in treatments if r["source_in_paper"] == "Table S1B"),
                   key=lambda r: r["precursor_feedstock"])
    if index(foods, ("precursor_feedstock",)).keys() != precursor.keys():
        raise ValueError("S1B/S3 join mismatch")
    weights = []
    for r in foods:
        name = r["precursor_feedstock"]
        vals = []
        for j in range(1, 4):
            key = name, f"pct_C18_{j}"
            cell = s3[key]
            value = Decimal(cell["reported_value"].replace(",", "."))
            if value != Decimal(precursor[name,][key[1]]) or cell["assessment"] != "match":
                raise ValueError(f"Invalid precursor cell {key}")
            vals.append(float(value))
        weights.append(vals)

    parents = []
    pure_ids = []
    for acid in ORDER:
        records = [r for r in treatments if r["precursor_feedstock"] == acid and r["ceramic"] == "yes"]
        if len(records) != 2 or any((r["temperature_C"], r["duration_h"], r["atmosphere"]) !=
                                    ("270", "5", "air (open tube)") for r in records):
            raise ValueError(f"Invalid reference pair {acid}")
        ids = [r["treatment_id"] for r in records]
        parents.append([profiles["laboratory_treatment", i] for i in ids])
        pure_ids.append(ids)
    measured = np.array([profiles["laboratory_treatment", r["treatment_id"]] for r in foods])
    return treatments, profiles, foods, np.array(weights), measured, np.array(parents), pure_ids
