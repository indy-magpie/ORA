"""Trace each long isomer record to the corresponding wide and primary cells."""
import argparse
from collections import Counter, defaultdict
import csv
from decimal import Decimal, InvalidOperation
import re

from treatment_cells import ARCHIVE, LETTERS, source_tables


def read_rows(path):
    with open(path, newline="") as stream:
        return list(csv.DictReader(stream))


def numeric(raw):
    try:
        return Decimal(raw)
    except InvalidOperation:
        return None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--laboratory-only", action="store_true")
    args = parser.parse_args()
    tables = source_tables()
    source = {}
    ids = set()
    # S1 uses anonymous printed rows. ORA-04 supplies the reviewed arm mapping.
    for cell in read_rows("data/audit/ORA-04-treatment-cells.csv"):
        letter = cell["field"]
        if letter not in list(LETTERS) or cell["assessment"] != "match":
            continue
        locator = cell["source_locator"]
        match = re.fullmatch(r"REF-0001 S1[AB] tbl([12]) r(\d+) column ([A-I])", locator)
        assert match and match[3] == letter
        raw = tables[int(match[1])-1][int(match[2])-1][8+LETTERS.index(letter)]
        assert raw == cell["source_representation"]
        key = ("laboratory_treatment", cell["treatment_id"], letter)
        assert key not in source
        source[key] = locator, raw
    if not args.laboratory_only:
        for table_no in (3, 4):
            for row_no, cells in enumerate(tables[table_no-1], 1):
                if len(cells) != 16 or not cells[0]:
                    continue
                assert cells[0] not in ids
                ids.add(cells[0])
                for letter, raw in zip(LETTERS, cells[6:15], strict=True):
                    if numeric(raw) is not None:
                        key = "field_sample", cells[0], letter
                        source[key] = f"REF-0001 S2 tbl{table_no} r{row_no} column {letter}", raw
        assert len(ids) == 51

    wide = {}
    for file, idcol, kind in [("treatments-1", "treatment_id", "laboratory_treatment"),
                              ("field_samples", "sample_id", "field_sample")]:
        if args.laboratory_only and kind == "field_sample":
            continue
        for record in read_rows(ARCHIVE / f"bondetti2021_{file}.csv"):
            for letter in LETTERS:
                raw = record[letter]
                if numeric(raw) is not None:
                    key = kind, record[idcol], letter
                    assert key not in wide
                    wide[key] = raw
    assert set(source) == set(wide)
    seen = set()
    sums = defaultdict(Decimal)
    zeros = Counter()
    assessments = Counter()
    with open("data/audit/ORA-05-isomer-cells.csv", "w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["legacy_row", "record_type", "record_id", "isomer", "long_pct",
                         "wide_pct", "source_locator", "reported_pct", "assessment"])
        for i, row in enumerate(read_rows(ARCHIVE / "bondetti2021_isomers_long.csv"), 1):
            kind, rid, letter = row["record_type"], row["record_id"], row["isomer"]
            if args.laboratory_only and kind == "field_sample":
                continue
            key = kind, rid, letter
            assert key in source and key not in seen
            seen.add(key)
            loc, raw = source[key]
            long = row["percent_of_APAA_C18"]
            equal = numeric(long) == numeric(wide[key]) == Decimal(raw)
            assessment = "match" if equal else "discrepancy"
            assessments[assessment] += 1
            writer.writerow([i, kind, rid, letter, long, wide[key], loc, raw, assessment])
            sums[kind, rid] += Decimal(raw)
            if Decimal(raw) == 0:
                zeros[kind] += 1
    assert seen == set(source)
    assert all(sum(key[:2] == pair for key in seen) == 9 for pair in sums)
    print("source/wide/long key counts:", len(source), len(wide), len(seen))
    print("assessments:", dict(assessments))
    print("complete profiles:", dict(Counter(kind for kind, rid in sums)))
    print("printed zeros:", dict(zeros))
    print("nine-isomer percentage sums:", min(sums.values()), "through", max(sums.values()))


if __name__ == "__main__":
    main()
