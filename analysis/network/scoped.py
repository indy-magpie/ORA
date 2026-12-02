"""Validate the five ORA provenance tables and draw the two-claim network."""
import argparse
import csv
import json
import re
import subprocess
import textwrap
from collections import Counter
from pathlib import Path

TABLES = {
    "REF": ("literature/references", "reference_id"),
    "CMP": ("network/compounds", "compound_id"),
    "RXN": ("network/reactions", "reaction_id"),
    "OBS": ("literature/observations", "observation_id"),
    "EVD": ("literature/evidence", "evidence_id"),
}
ALLOWED = {
    "source_kind": "primary_paper review thesis dataset project_note",
    "access_status": "read_directly read_via_citation metadata_only not_accessed",
    "entity_type": "defined_structure unresolved_isomer compound_class",
    "identity_status": "reported_assignment tentative_assignment unresolved project_hypothesis",
    "mechanism_status": "proposed supported disputed superseded",
    "observation_status": "reported not_detected below_quantification not_reported not_applicable uncertain",
    "extraction_method": "transcribed digitised source_file legacy_import",
    "review_status": "unreviewed source_checked disputed superseded",
    "relation": "supports contradicts context_only",
    "assertion_type": "reported_observation author_interpretation project_hypothesis",
    "access_basis": "direct_source secondary_citation project_record",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load_tables(root):
    tables = {}
    for prefix, (name, key) in TABLES.items():
        records = {}
        with (root / "data" / (name + ".csv")).open(newline="") as stream:
            for row in csv.DictReader(stream):
                identifier = row[key]
                require(re.fullmatch(prefix + r"-[0-9]{4}", identifier) and identifier not in records, identifier)
                require(None not in row and None not in row.values(), f"{identifier}: malformed row")
                for field in ALLOWED.keys() & row.keys():
                    require(row[field] in ALLOWED[field].split(), f"{identifier}: invalid {field}")
                records[identifier] = row
        tables[prefix] = records
    return tables


def validate(tables):
    refs, compounds, reactions, observations, evidence = (tables[key] for key in TABLES)
    for key, reaction in reactions.items():
        for field in ("reactant_ids", "product_ids"):
            for compound in reaction[field].split(";"):
                require(compound in compounds, f"{key}: unknown participant {compound}")
        require(reaction["notes"], f"{key}: missing conditions")
    for key, obs in observations.items():
        require(obs["reference_id"] in refs and obs["compound_id"] in compounds, f"{key}: broken reference")
        require(obs["source_locator"] and obs["experiment_id"], f"{key}: missing experiment or locator")
        if obs["observation_status"] == "reported":
            require(obs["reported_value"] and obs["reported_unit"], f"{key}: missing measurement")
    subjects = set()
    cited_obs = set()
    for key, item in evidence.items():
        subject, ref, oid = (item[field] for field in ("subject_id", "reference_id", "observation_id"))
        require(subject in compounds or subject in reactions, f"{key}: unknown subject")
        require(ref in refs and item["source_locator"] and item["statement"], f"{key}: incomplete attribution")
        if item["assertion_type"] == "reported_observation":
            require(oid in observations, f"{key}: missing observation")
        if oid:
            require(oid in observations and observations[oid]["reference_id"] == ref, f"{key}: observation/source mismatch")
            if subject in compounds:
                require(observations[oid]["compound_id"] == subject, f"{key}: observation/compound mismatch")
            cited_obs.add(oid)
        if item["assertion_type"] == "project_hypothesis":
            require(refs[ref]["source_kind"] == "project_note" and item["access_basis"] == "project_record" and not oid,
                    f"{key}: project hypothesis needs a project record")
        subjects.add(subject)
    require(subjects == compounds.keys() | reactions.keys(), "missing compound or reaction evidence")
    require(cited_obs == observations.keys(), "unlinked observation")
    cells = [(o["reference_id"], o["experiment_id"], o["source_locator"]) for o in observations.values()]
    require(len(set(cells)) == len(cells), "duplicate experimental cell")
    print(" ".join(f"{key}={len(records)}" for key, records in tables.items()))
    for experiment, count in sorted(Counter(o["experiment_id"] for o in observations.values()).items()):
        print(f"{experiment}: {count} endpoint measurements")


def draw(tables, out):
    out.mkdir(parents=True, exist_ok=True)
    dot = ['digraph ORA {', 'graph [rankdir=LR, bgcolor="white", pad=0.2, nodesep=0.5, ranksep=0.7];',
           'node [shape=box, style="rounded,filled", fillcolor="#edf4f1", color="#496459", fontname="DejaVu Sans"];',
           'edge [fontname="DejaVu Sans", fontsize=10, color="#305d53"];']
    participants = {compound for edge in tables["RXN"].values()
                    for field in ("reactant_ids", "product_ids") for compound in edge[field].split(";")}
    for key, row in tables["CMP"].items():
        if key not in participants:
            continue
        label = json.dumps("\n".join(textwrap.wrap(row["label"], 20)))
        dot.append(f'"{key}" [label={label}];')
    for key, row in tables["RXN"].items():
        claims = [e for e in tables["EVD"].values() if e["subject_id"] == key]
        if any(e["assertion_type"] == "project_hypothesis" for e in claims):
            label, style = "Proposed test (CL-72)\nconversion unmeasured", 'style=dashed, color="#805b38"'
        else:
            label, style = "Oleate origin inferred\nfrom frying-oil products", "style=solid"
        for reactant in row["reactant_ids"].split(";"):
            for product in row["product_ids"].split(";"):
                dot.append(f'"{reactant}" -> "{product}" [label={json.dumps(label)}, {style}];')
    path = out / "ring-network.dot"
    path.write_text("\n".join(dot + ["}"]) + "\n")
    subprocess.run(["dot", "-Tsvg", str(path), "-o", str(out / "ring-network.svg")], check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--out", type=Path, help="also render DOT and SVG using Graphviz")
    args = parser.parse_args()
    loaded = load_tables(args.root)
    validate(loaded)
    if args.out:
        draw(loaded, args.out)
