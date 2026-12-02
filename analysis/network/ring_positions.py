"""Calculate conditional side-chain indices for an intact C18 skeleton (ORA-16)."""
import argparse
import csv
import re
from collections import defaultdict
from pathlib import Path

NETWORK = Path("recovered/network")
AUDIT = Path("data/audit")


def read(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def write(path, rows):
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, rows[0], lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def chains(start,end):
    if not 1 < start <= end < 18:
        raise ValueError(f"Invalid internal C18 ring span: {start}–{end}")
    acid,ring,alkyl = start-1,end-start+1,18-end
    if acid+ring+alkyl != 18:
        raise ValueError("Carbon balance failed")
    return acid,ring,alkyl


def run(out):
    out.mkdir(parents=True,exist_ok=True)
    indices = {}
    for filename in ("isomer_assignments.csv","isomer_assignments-1.csv"):
        current = {int(r["n_alkyl"].split()[0]):r["letter"] for r in read(NETWORK/filename)}
        if indices and indices!=current:
            raise ValueError("Snapshot letter arithmetic differs")
        indices=current
    crosswalk=read(AUDIT/"ORA-05-assignment-crosswalk.csv")
    if {r["cross_study_identity"] for r in crosswalk}!={"unresolved"}:
        raise ValueError("Reassess ORA-05 cross-study assumptions")
    ref=next(r for r in read(Path("results/2026-12-01-bondetti-reviewed/reference.csv")) if r["acid"]=="C18:1")
    observations=defaultdict(list)
    for r in read(Path("data/literature/observations.csv")):
        if r["reference_id"]=="REF-0002":
            match=re.search(r"ring C(\d+)–C(\d+)",r["notes"])
            observations[tuple(map(int,match.groups()))].append(r["observation_id"])
    source=read(AUDIT/"ORA-16-source-positions.csv")
    identified={(int(r["ring_start"]),int(r["ring_end"])) for r in source if r["status"]=="identified"}
    if identified!=set(observations):
        raise ValueError("Primary and reviewed ring positions differ")
    conditional = "Conditional arithmetic only; ORA-05 cross-study letter identities unresolved."
    rows=[]
    for r in source:
        s,e=int(r["ring_start"]),int(r["ring_end"])
        acid,ring,alkyl=chains(s,e)
        n,m=alkyl-1,acid-1
        letter=indices.get(n,"") if ring==6 else ""
        rows.append(dict(**r,reviewed_obs="|".join(observations.get((s,e),[])),parent_C=18,
                         acid_side_C_including_C1=acid,ring_size=ring,alkyl_side_C_including_methyl=alkyl,
                         acid_side_CH2=m,alkyl_side_CH2=n,conditional_APAA_n=n if ring==6 else "",
                         conditional_APAA_m=m if ring==6 else "",Scharmann_n_if_six=alkyl if ring==6 else "",
                         nominal_letter=letter,REF0001_same_letter_fraction=ref[letter] if letter else "",
                         comparison=conditional if letter else "Five-membered span; no six-carbon aromatic mapping."))
    write(out/"positions.csv",rows)
    anchors=[]
    for start,end,n,m,letter,key in [(9,14,3,7,"F","C014"),(10,15,2,8,"G","C015")]:
        acid,ring,alkyl=chains(start,end)
        if (alkyl-1,acid-1,indices[alkyl-1],ring)!=(n,m,letter,6):
            raise ValueError(f"Anchor failed for {key}")
        anchors.append(dict(archived_compound=key,ring_start=start,ring_end=end,n=n,m=m,
                            letter=letter,source=f"recovered/network/compounds.csv#{key}; isomer_assignments.csv#{letter}",
                            scope="Archived triene mechanism as arithmetic control only. "+conditional))
    write(out/"anchor-checks.csv",anchors)
    profile=[]
    for r in crosswalk:
        letter=r["REF-0001_peak"]
        profile.append(dict(REF0001_letter=letter,mean_C18_1_fraction=ref[letter],replicate_ids=ref["replicate_ids"],
                            Evershed_range_as_archived="within reported E–I range" if letter in "EFGHI" else "outside reported E–I range",
                            Evershed_maxima_as_archived=letter in "EF",
                            locator="recovered/network/reaction_evidence.csv#R010/S-Evershed2008; REF-0001 S1A C18:1 powder pair",
                            scope=conditional))
    write(out/"profile-comparison.csv",profile)
    print(f"{len(rows)} spans; {len(identified)} identified; 2 anchored checks; {len(profile)} conditionally compared profile labels.")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out",type=Path)
    run(parser.parse_args().out)
