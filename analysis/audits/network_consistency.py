"""New ORA-14 audit of the independent recovered snapshots. Run from repository root."""
import argparse
import csv
import itertools
import re
from collections import Counter, defaultdict
from pathlib import Path

NETWORK = Path("recovered/network")
INTEGRATION = Path("recovered/integration")


def family(path):
    return re.sub(r"-\d+$", "", path.stem)


def key(row, kind):
    if kind == "reaction_evidence":
        return " | ".join(row[k] for k in ("reaction_id", "study_id", "experiment_id"))
    return next(iter(row.values()))


def check(output):
    records = {}
    families = defaultdict(list)
    findings = []

    def add(path, original, category, test, counterpart, value, consequence):
        findings.append((str(path), original, category, test, str(counterpart), value, consequence))

    for path in sorted([*NETWORK.glob("*.csv"), *INTEGRATION.glob("*.csv")]):
        kind = family(path)
        families[kind].append(path)
        with path.open(newline="") as stream:
            rows = list(csv.DictReader(stream))
        counts = Counter(key(r, kind) for r in rows)
        records[path] = {}
        for number, row in enumerate(rows, 1):
            k = key(row, kind)
            if counts[k] != 1 or not k:
                raise ValueError(f"Non-unique or empty key in {path} at {number}: {k}")
            records[path][k] = row
            add(path, k, "inventory", "key verified", "", f"data row {number}", "Use the file and key together.")
            for field, value in row.items():
                if field.endswith("_grade") or field in {"strength", "source_access", "tag"}:
                    add(path, k, "mechanical", field, "", value, "Retain the original vocabulary and scope.")
            if kind == "isomer_assignments":
                n, m = [int(re.match(r"\d+", row[f]).group()) for f in ("n_alkyl","m_methylene")]
                add(path,k,"mechanical","chain index sum","",str(n+m),"Arithmetic only; letter alignment remains conditional.")
            if kind == "compounds" and k in {"C001","C002","C003","C004","C005","C006"}:
                sm = row["smiles"]
                if not re.fullmatch(r"[C=/\\]+\(=O\)O", sm):
                    raise ValueError(f"Unexpected SMILES format for {k}")
                chain = sm.split("(")[0]
                length = chain.count("C")
                pos = sorted(length - chain[:m.start()].count("C") for m in re.finditer("=",chain))
                formula = f"C{length}H{2*length-2*len(pos)}O2"
                match = formula == row["formula"] and ",".join(map(str,pos)) == row["double_bond_positions"]
                add(path,k,"mechanical","linear acid formula and positions","",f"{match}; {formula}; {pos}","Checks the specified linear acids only.")
        print(path, len(rows), "unique keys")

    for paths in families.values():
        for a,b in itertools.combinations(paths,2):
            for k in sorted(records[a].keys() | records[b].keys()):
                if k not in records[a] or k not in records[b]:
                    present, absent = (a,b) if k in records[a] else (b,a)
                    add(present,k,"version","key absent from comparator",absent,"","Snapshot-specific record.")
                    continue
                left,right = records[a][k],records[b][k]
                for f in sorted(left.keys() | right.keys()):
                    if left.get(f) != right.get(f):
                        add(a,k,"version",f,f"{b}#{k}",f"{left.get(f,'[no column]')} → {right.get(f,'[no column]')}","Read each value in its own snapshot.")

    for rp in families["reactions"]:
        rs = records[rp]
        incoming = {r["product_id"] for r in rs.values() if r["product_id"]}
        outgoing = {r["reactant_id"] for r in rs.values()}
        for cp in families["compounds"]:
            for rid,r in rs.items():
                for field in ("reactant_id","product_id"):
                    target = r[field]
                    if target and target not in records[cp]:
                        add(rp,rid,"mechanical",field,cp,target,"Incompatible file pairing; no repair.")
            for cid,r in records[cp].items():
                if cid not in incoming | outgoing:
                    add(cp,cid,"mechanical","no incident reaction",rp,"","Isolated for this comparison.")
                if cid in incoming - outgoing and "intermediate" in " ".join(r.values()).lower():
                    add(cp,cid,"screen","intermediate mentioned; no onward edge",rp,"","Terminal topology; inspect the record before treating it as a mechanistic gap.")
        for ep in families["reaction_evidence"]:
            observed = {r["reaction_id"] for r in records[ep].values()}
            for rid in sorted(rs.keys()-observed):
                add(rp,rid,"mechanical","no evidence key",ep,"","No supporting record in this pairing.")
            for k,r in records[ep].items():
                if r["reaction_id"] not in rs:
                    add(ep,k,"mechanical","reaction absent",rp,r["reaction_id"],"Incompatible pairing.")
                if r["strength"] == "ENDPOINT_ONLY" and r["reaction_id"] in rs:
                    add(ep,k,"screen","endpoint-only evidence",f"{rp}#{r['reaction_id']}",rs[r["reaction_id"]]["product_id"],"Check measured species against edge before causal use.")
    # These are readings of archive records, independent of graph topology.
    judgments = {
        "compounds":{"C021":("CL-02","Class retains superseded origin."),"C024":("CL-05","Postulated desaturation product lacks a demonstrated onward step.")},
        "reactions":{"R005":("CL-03","Monocyclic IMDA label conflicts with register correction."),"R006":("CL-03","Second IMDA label requires the same distinction."),"R014":("CL-02","APAA to phenyl-acid edge retains withdrawn attribution."),"R019":("CL-11","Triene-to-dienyl edge does not represent the matrix C18:2-to-cyclohexene proposal."),"R025":("CL-11","Analytical Pd/C aromatisation and decarboxylation complicate the drawn carboxyl-retaining edge."),"R028":("CL-01","Drawn co-product remains in graph despite later negative evidence."),"R030":("CL-03","Single edge combines bicyclic ring formation and aromatisation.")},
        "claims":{"CL-12":("README-4.md lines 64–65","Index range uses a different origin; convert before comparing."),"CL-16":("phd_material_experiments.csv LBX-1A–1C and LBX-2A–2C","Single preparation per condition limits generalisation; check temperatures by row."),"CL-17":("phd_material_experiments.csv LBX-2C","One granite preparation; no population error estimate."),"CL-18":("phd_actualistic_experiments.csv X01–X04","Four griddle records share one experiment label; independent heating events and an exact minimum are unestablished."),"CL-26":("CL-50; ORA-12","Between-study distance requires unresolved letter alignment; equal nominal temperatures exist despite different systems."),"CL-31":("CL-50","A short-chain interpretation of H requires cross-study structural alignment."),"CL-32":("CL-42; CL-54","Unmeasured mineralogy and unreplicated cells limit route attribution."),"CL-53":("compounds.csv C020","Homologue class does not give an EPA/DHA precursor experiment.")}}
    judgments["compounds"].update({
        "C028":("alpha-C18:3 matrix, intermediate_observed","No isolation asserted here but the matrix reports isolable assigned alkali material. Compare preparation and species before equating them."),
        "C029":("CL-11","One fitted identity has a recorded synthetic standard."),
        "C030":("CL-11","A second fitted identity has a recorded synthetic standard."),
        "C031":("CL-11","Recorded as inferred; conflicts with three standard-matched product identities."),
        "C032":("CL-11; CL-50; CL-52","Synthesised standard reported absent; letter I cannot establish a cross-study contradiction."),
        "C036":("CL-01","Obligate co-product label survives later negative evidence.")})
    judgments["reactions"]["R027"]=("CL-01","Disproportionation retained from a separate industrial setting; preserve source-specific conditions.")
    judgments["claims"].update({"CL-11":("compounds-1.csv#C029–C032","Count of three standard-matched products conflicts with two recorded matches and one inferred identity."),
        "CL-52":("CL-50; isomer_assignments-1.csv#I","Apparent conflict depends on unresolved structural alignment.")})
    judgments["reactions"]["R032"]=("CL-10; C040","The no-cyclisation label obscures small reported amounts.")
    judgments["compounds"]["C040"]=("CL-10; R032","Keep trace response distinct from a measured zero.")
    judgments["claims"]["CL-40"]=("R026/Sagredos; expanded matrix alpha-triene row","Alkali solution and fired ceramic do not constitute the same control.")
    for letter in ("E","F","G","I"):
        add(NETWORK/"isomer_assignments-1.csv",letter,"interpretation","basis of Michael assignments","claims.csv#CL-11; CL-52",
            records[NETWORK/"isomer_assignments-1.csv"][letter]["michael1966"],"Distinguish standard match, inference, and synthesis of an undetected isomer.")
    for kind,mapping in judgments.items():
        for p in families[kind]:
            for k,(other,consequence) in mapping.items():
                if k in records[p]:
                    add(p,k,"interpretation","register comparison",other,"",consequence)
    for p in families["reaction_evidence"]:
        for k,r in records[p].items():
            rid = r["reaction_id"]
            refs = {"R005":"CL-03","R006":"CL-03","R010":"CL-05","R011":"CL-30","R014":"CL-02","R025":"CL-11","R028":"CL-01","R031":"CL-02"}
            if rid in refs:
                add(p,k,"interpretation","claim comparison",refs[rid],r["strength"],"Read the recorded observation separately from its assignment to this edge; see audit discussion.")
    for path in families["precursor_mechanism_matrix"]:
        for k,row in records[path].items():
            if k.startswith("alpha-C18:3"):
                add(path,k,"interpretation","intermediate isolation","compounds-1.csv#C028",row["intermediate_observed"],"The matrix reports isolable alkali dienes; C028 denies isolation. C033 is a distinct monoene.")
            if k.startswith("C18:1"):
                add(path,k,"interpretation","scope of prior desaturation","claims.csv#CL-30; integration notes lines 20–24",row["requires_prior_desaturation"],"Alkaline-route condition and universal prerequisite have different scope.")
            if k.startswith("C18:2"):
                add(path,k,"interpretation","standard count","claims.csv#CL-11; compounds-1.csv#C029–C032",row["thermal_radical"],"Check three reported identifications against two standard matches and one inference.")
                add(path,k,"interpretation","radical-route substrate","reactions.csv#R019; reactions-1.csv#R019",row["thermal_radical"],"Do not join to the triene edge as a reaction of the same substrate.")
            if k.startswith(("C20","C22")):
                add(path,k,"interpretation","long-chain extrapolation","claims.csv#CL-53",row["APAA_grade"],"Separate a homologue measurement from controlled precursor heating.")
    for path in families["reaction_evidence"]:
        for k,r in records[path].items():
            study=r["study_id"]
            rid=r["reaction_id"]
            access_notes = {
                ("R007","S-Evershed2008"):("README-4.md lines 13–17; R023/Hase","Hase described as unread in this note while later records give direct access."),
                ("R023","S-Matikainen2003"):("R023/Hase","Check the cited study itself; citing access differs from primary access."),
                ("R027","S-Hase1978"):("R027/Scharmann","This note calls Scharmann unread while the expanded evidence cites its scheme directly."),
                ("R020","S-DestaillatsAngers2005"):("integration notes lines 5–10","Integration notes report reading the review; its upstream experiments are a separate access question.")
            }
            if (rid,study) in access_notes:
                other,reading=access_notes[(rid,study)]
                add(path,k,"interpretation","access discrepancy",other,r["source_access"],reading)
            if rid=="R012" and study in {"S-Michael1966","S-Hase1978","S-Langley2024"}:
                add(path,k,"interpretation","different substrate","R012 C001; CL-17–18; CL-54",r["substrate_catalyst"],"Mixed or diene materials on a triene edge cannot identify a unique precursor. Preserve one-sample and field-design limits.")
            if (rid,study)==("R009","S-Langley2024"):
                add(path,k,"interpretation","letter alignment","CL-50",r["observation"],"The physical side chains underlying E/H are unresolved across studies.")
            if rid=="R012" and "YIELD IN THE CORPUS" in r["notes"]:
                add(path,k,"interpretation","yield-count conflict","CL-11; R012/Michael and Evershed",r["observation"],"Triene conversion on potsherd and an aromatic fraction relative to methyl linoleate have different substrates and measurement chains.")
            if study=="S-Michael1966" and rid in {"R019","R024","R025","R009","R012"}:
                add(path,k,"interpretation","preparation or subsequent treatment","CL-11; C18:2 matrix; reactions-1.csv#R024",r["conditions"],"R019 reports dilution with methyl laurate, R012 reports neat ester; R024 refers back to the mixture, R009 omits dilution and R025 describes subsequent Pd/C treatment.")
            if rid=="R032":
                add(path,k,"interpretation","scope of alkaline exclusion","CL-30",r["notes"],"A negative direct diene control does not test an upstream desaturation route.")
                add(path,k,"interpretation","nominal negative control","CL-10; compounds-1.csv#C040",r["observation"],"Trace cyclic products are reported; a blank product field must not become an exact zero.")
            if (rid,study)==("R026","S-Sagredos1971"):
                add(path,k,"interpretation","alkali versus ceramic","CL-40",r["conditions"],"An alkaline preparation is not a ceramic control.")
    materials = {"ceramic":"M-ceramic","sandstone":"M-sandstone","granite":"M-granite",
                 "sandstone (commercial tile)":"M-sandstone","stone (pit, Latvia)":"M-pitstone"}
    for kind in ("phd_material_experiments","phd_actualistic_experiments"):
        for path in families[kind]:
            for k,r in records[path].items():
                target=materials[r["material"]]
                assert target in records[INTEGRATION/"materials.csv"]
                add(path,k,"interpretation","material label mapping",INTEGRATION/"materials.csv",target,"Material is a text description; mineralogical equivalence is unverified.")
    output.parent.mkdir(parents=True,exist_ok=True)
    with output.open("w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(["file","original_key","category","check","compared_with","value","consequence"])
        w.writerows(findings)
    print(len(findings),"audit rows")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    check(parser.parse_args().output)
