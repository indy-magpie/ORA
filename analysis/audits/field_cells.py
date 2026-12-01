"""Audit each S2 field entry against the frozen transcription, from repository root."""
from collections import Counter
import csv
from decimal import Decimal

from treatment_cells import ARCHIVE, LETTERS, compare, source_tables


def main():
    with (ARCHIVE / "bondetti2021_field_samples.csv").open(newline="") as stream:
        records = list(csv.DictReader(stream))
    frozen = {r["sample_id"]: r for r in records}
    assert len(frozen) == len(records) == 51
    counts = Counter()
    seen = set()
    with open("data/audit/ORA-06-field-cells.csv", "w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["sample_id", "vessel_group", "field", "legacy_value",
                         "reference_id", "source_locator", "source_value", "assessment"])
        for tbl, table in enumerate(source_tables()[2:4], 3):
            for n, row in enumerate(table, 1):
                if len(row) != 16 or not row[0]:
                    continue
                sid = row[0]
                assert sid not in seen
                seen.add(sid)
                rec = frozen[sid]
                group = "Exp1-Blk" if sid.startswith("Exp1-Blk-") else sid.split("-")[0]

                def record(field, column, value, status=None):
                    status = status or compare(value, rec[field])
                    writer.writerow([sid, group, field, rec[field], "REF-0001",
                                     f"S2 Word table {tbl} row {n}, {column}", value, status])
                    counts[status] += 1

                record("sample_id", "Sample No", sid)
                burial = "before burial" if tbl == 3 else "after burial"
                assert burial == rec["burial_state"]
                record("burial_state", "section header", "Before burial" if tbl == 3 else "After burial (6 months)", "mapped")
                record("duration_h", "Cooking time (h)", row[1])
                conflict = sid == "Exp1-Blk-cer-bur"
                assert row[2].rstrip("*") == rec["foodstuff"]
                record("foodstuff", "Foodstuff cooked", row[2],
                       "source context conflict" if conflict else "food label agrees")
                skimmed = "yes" if "*" in row[2] else "no"
                record("skimmed_lipid", "Foodstuff cooked; S2 caption (*)", row[2],
                       "correct to skimmed" if skimmed != rec["skimmed_lipid"] else "marker agrees")
                record("matrix", "Type of samples", row[3])
                for field, val in zip(("APAA_C18_detected", "APAA_C20_detected"), row[4:6]):
                    if val == "?":
                        assert rec[field] == "uncertain"
                        record(field, field, val, "uncertain")
                    else:
                        record(field, field, val)
                for field, raw in zip([*LETTERS, "APAA_C20_over_C18"], row[6:], strict=True):
                    if raw == "-":
                        assert rec[field] == "NOT_OBTAINABLE"
                    record(field, field, raw, "unavailable" if raw == "-" else None)
                if row[10] == "-":
                    assert rec["E_over_H"] == "NOT_OBTAINABLE"
                    record("E_over_H", "E/H from displayed percentages", "-", "unavailable")
                else:
                    difference = abs(Decimal(rec["E_over_H"]) - Decimal(row[10]) / Decimal(row[13]))
                    record("E_over_H", "E/H from displayed percentages", f"{row[10]}/{row[13]}",
                           "derived within 0.0005" if difference <= Decimal("0.0005") else "discrepancy")
    assert seen == set(frozen)
    print(f"{len(seen)} source IDs; {sum(counts.values())} checked cells", sorted(counts.items()))


if __name__ == "__main__":
    main()
