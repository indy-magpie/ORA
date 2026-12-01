"""Compare all three precursors to REF-0001 Table S3 from the repository root."""
import csv
from decimal import Decimal
import hashlib
from pathlib import Path
from xml.etree import ElementTree
from zipfile import ZipFile

source = Path("work/primary/PMC8247306/ARCM-63-594-s001.docx")
assert hashlib.sha256(source.read_bytes()).hexdigest() == "bf7edd3640792317ecd95e802e3f6d1367ed665c0fabce33f98ff42588d616d7"
with ZipFile(source) as archive:
    document = ElementTree.fromstring(archive.read("word/document.xml"))
ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
table = document.findall(".//w:tbl", ns)[4]
source_rows = {}
for index, row in enumerate(table.findall("w:tr", ns), 1):
    cells = ["".join(t.text or "" for t in c.findall(".//w:t", ns)) for c in row.findall("w:tc", ns)]
    if index == 1:
        headers = cells
        assert headers == ["Product", "Yielding C18:1 (%)", "Yielding C18:2 (%)", "Yielding C18:3 (%)"]
    elif len(cells) == 1:
        group = cells[0]
    else:
        assert len(cells) == 4 and cells[0] not in source_rows
        source_rows[cells[0]] = index, group, cells[1:]

with open("recovered/bondetti/bondetti2021_precursor_ufa.csv", newline="") as stream:
    frozen = list(csv.DictReader(stream))
assert len(frozen) == len(source_rows) == 39
assert {r["product"] for r in frozen} == set(source_rows)
with open("data/audit/ORA-03-precursor-cells.csv", "w", newline="") as stream:
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(["legacy_row", "product", "commodity_group", "field", "legacy_value",
                     "reference_id", "source_locator", "reported_value", "unit",
                     "assessment", "three_column_sum_pct"])
    for ordinal, record in enumerate(frozen, 1):
        product = record["product"]
        row, group, values = source_rows[product]
        assert group == record["commodity_group"] and record["source_in_paper"] == "Table S3"
        total = sum(Decimal(v.replace(",", ".")) for v in values)
        for part, value in enumerate(values, 1):
            field = f"pct_C18_{part}"
            match = Decimal(value.replace(",", ".")) == Decimal(record[field])
            writer.writerow([ordinal, product, group, field, record[field], "REF-0001",
                             f"S3 row {row}, {headers[part]}", value, "%",
                             "match" if match else "discrepancy", total])
        if abs(total - 100) > 1:
            print(product, total)
print(f"{len(frozen)} products; {3 * len(frozen)} cells compared")
