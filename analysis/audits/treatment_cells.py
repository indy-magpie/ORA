"""Audit the frozen treatment cells against REF-0001. Run from repository root."""
from collections import Counter
import csv
from decimal import Decimal, InvalidOperation
import hashlib
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

RAW = Path("work/primary/PMC8247306")
ARCHIVE = Path("recovered/bondetti")
LETTERS = "ABCDEFGHI"


def source_tables():
    docx = RAW / "ARCM-63-594-s001.docx"
    assert hashlib.sha256(docx.read_bytes()).hexdigest() == "bf7edd3640792317ecd95e802e3f6d1367ed665c0fabce33f98ff42588d616d7"
    with ZipFile(docx) as archive:
        root = ET.fromstring(archive.read("word/document.xml"))
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    tables = []
    for tbl in root.findall(".//w:tbl", ns):
        rows = []
        for row in tbl.findall("w:tr", ns):
            rows.append(["".join(t.text or "" for t in c.findall(".//w:t", ns))
                         for c in row.findall("w:tc", ns)])
        tables.append(rows)
    return tables


def compare(source, legacy):
    try:
        equal = Decimal(source) == Decimal(legacy)
    except InvalidOperation:
        equal = source.strip() == legacy.strip()
    return "match" if equal else "discrepancy"


def main():
    tables = source_tables()
    with (ARCHIVE / "bondetti2021_treatments-1.csv").open(newline="") as stream:
        frozen = list(csv.DictReader(stream))
    # Word tables 1 and 2 contain S1. Its food section spans the page break.
    pairs = [(f"S1A tbl1 r{i}", tables[0][i-1]) for i in range(5, 23)]
    foods = {}
    for table_no, table in enumerate(tables[:2], 1):
        for i, cells in enumerate(table, 1):
            if table_no == 1 and i < 26:
                continue
            if len(cells) == 1:
                group = cells[0]
            elif len(cells) == 20 and cells[0].strip():
                key = cells[0].strip()
                assert key not in foods
                foods[key] = f"S1B tbl{table_no} r{i}", cells, group
    assert len(foods) == 39 and len(frozen) == 75
    xml = ET.parse(RAW / "article.xml")
    main_rows = xml.findall(".//table-wrap[@id='arcm12631-tbl-0001']//tr")[1:]
    assert len(main_rows) == len(pairs)
    counts = Counter()
    with open("data/audit/ORA-04-treatment-cells.csv", "w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["treatment_id", "field", "legacy_value", "source_locator",
                         "source_representation", "assessment"])
        for ordinal, record in enumerate(frozen):
            lab = ordinal < 36
            without = lab and ordinal % 2 == 1
            if lab:
                j = ordinal // 2
                loc, s = pairs[j]
                group = "reference oil / pure fatty acid"
                primary = ["".join(c.itertext()).strip() for c in main_rows[j]]
                assert primary[1:3] == s[1:3]
                assert primary[4].lower() == s[3]
                assert [a.lower() for a in primary[5:7]] == [s[6], s[19]]
            else:
                loc, s, group = foods[record["precursor_feedstock"]]
            assert s[0].strip() == record["precursor_feedstock"]
            assert record["ceramic"] == ("no" if without else "yes")
            seen = set()

            def add(field, column, raw, decision=None):
                assert field not in seen
                seen.add(field)
                decision = decision or compare(raw, record[field])
                counts[decision] += 1
                writer.writerow([record["treatment_id"], field, record[field],
                                 f"REF-0001 {loc} {column}", raw, decision])

            add("precursor_feedstock", "Product", s[0])
            add("duration_h", "Cooking time (h)", s[1])
            add("temperature_C", "Cooking temperature (°C)", s[2])
            assert record["atmosphere"] == ("nitrogen (sealed)" if s[3] == "yes" else "air (open tube)")
            if s[3] == "yes":
                add("atmosphere", "Sealed; laboratory methods paragraph 2; Fig. S1 caption",
                    "yes | sealed under nitrogen | evacuated", "gas preparation unresolved")
            else:
                add("atmosphere", "Sealed + laboratory methods", s[3], "condition mapped")
            add("ceramic", "without-powder column" if without else "Pottery amount (mg)",
                "without pottery powder" if without else s[4], "arm mapped")
            if without:
                assert record["ceramic_powder_mg"] == "0"
            add("ceramic_powder_mg", "arm / Pottery amount (mg)", "without pottery powder" if without else s[4],
                "derived absence of added powder" if without else None)
            if lab and s[5] != primary[3]:
                add("feedstock_mg", f"approximate product amount; main Table 1 data row {j+1}",
                    f"S1A {s[5]} mg | Table 1 {primary[3]} mg", "source conflict")
            else:
                add("feedstock_mg", "approximate product amount (mg)", s[5])
            add("commodity_group", "group heading / product", s[0] if lab else group,
                "project category" if lab else "source group with CSV subclass (see PCA text)")
            add("APAA_C18_detected", "C18 formed without pottery powder" if without else "C18 formed",
                s[19] if without else s[6])
            add("APAA_C20_detected", "C20 formed (powder arm only)", "" if without else s[7],
                "unreported for arm" if without else None)
            add("total_APAA_yield", "table headings; no total yield", "", "unreported")
            for offset, key in enumerate([*LETTERS, "APAA_C20_over_C18", "UFA_C20_over_C18"], 8):
                raw = "" if without else s[offset]
                if without:
                    status = "unreported for arm"
                elif raw in ("-", ""):
                    status = "dash in source" if raw else "blank in source"
                else:
                    status = None
                add(key, f"column {key}", raw, status)
            if not without and s[12] not in ("-", "") and Decimal(s[15]) > 0:
                ratio = Decimal(s[12]) / Decimal(s[15])
                ok = abs(ratio - Decimal(record["E_over_H"])) <= Decimal("0.0005")
                add("E_over_H", "E (%) / H (%)", f"{s[12]} / {s[15]}",
                    "derived within 0.0005" if ok else "discrepancy")
            else:
                add("E_over_H", "E/H missing components", "", "unavailable")
            assert seen == set(record) - {"treatment_id", "study_id", "series", "source_in_paper", "notes"}
    print("75 treatment records; assessment counts", sorted(counts.items()))


if __name__ == "__main__":
    main()
