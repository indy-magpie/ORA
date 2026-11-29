# -*- coding: utf-8 -*-
"""09_experimental_bridge.py

LEVEL 0  Calibration. Does the Langley ceramic arm reproduce Bondetti's ceramic
         result? Studies are NOT pooled; the discrepancy is quantified.
LEVEL 1  Does substrate affect APAA formation and amount, within Langley's own
         analytical series?
LEVEL 2  Does substrate alter relative isomer composition, within that series?

CONDITIONS ARE NOT MATCHED between studies. Bondetti's rapeseed series ran at
270 C; Langley's at 200 and 350 C. There is no shared temperature. Everything at
Level 0 is therefore a bracketing comparison, not a replication test, and is
labelled as such.
"""
import numpy as np, pandas as pd, sys
sys.path.insert(0, "/home/claude/apaa/analysis")
import apaa_common as ac

ISO = list("ABCDEFGHI")
np.set_printoptions(suppress=True)

def banner(t): print("\n" + "=" * 74 + f"\n{t}\n" + "=" * 74)

L = pd.read_csv("/home/claude/apaa/network/phd_material_experiments.csv")
L = L[L.APAA_C18_detected == "yes"].copy()
LX = L[[f"{c}_pct" for c in ISO]].to_numpy(float) / 100
LX = LX / LX.sum(1, keepdims=True)

B = ac.load("treatments")
B = B[B.precursor_feedstock.str.contains("Rape seed oil")]
bd, BX = ac.compositions(B)
bd, _ = ac.numeric(bd, ["temperature_C", "duration_h"])

banner("LEVEL 0  CALIBRATION: Langley ceramic versus Bondetti ceramic")
print("  CONDITION MISMATCH, stated up front:")
print(f"    Bondetti rapeseed + ceramic: {sorted(set(bd.temperature_C.astype(int)))} C, "
      f"{sorted(set(bd.duration_h.astype(int)))} h")
print(f"    Langley  rapeseed + ceramic: {sorted(set(L[L.material=='ceramic'].temperature_C.astype(int)))} C, "
      f"{sorted(set(L[L.material=='ceramic'].duration_h.astype(int)))} h")
print("    No shared temperature. This is a BRACKETING comparison, not a replication test.")

lc = LX[(L.material == "ceramic").to_numpy()]
lc_lab = L.loc[L.material == "ceramic", "sample_id"].tolist()
print(f"\n  Langley ceramic profiles (n={len(lc)}): {lc_lab}")
print(pd.DataFrame(lc * 100, index=lc_lab, columns=ISO).round(1).to_string())
print(f"\n  Bondetti ceramic rapeseed profiles (n={len(BX)}):")
print(pd.DataFrame(BX * 100, index=[f"{int(t)}C/{int(h)}h/{'N2' if 'nitro' in a else 'air'}"
      for t, h, a in zip(bd.temperature_C, bd.duration_h, bd.atmosphere)],
      columns=ISO).round(1).to_string())

D = np.array([[ac.tvd(a, b) for b in BX] for a in lc])
print(f"\n  Between-study ceramic TVD: min {D.min():.3f}, median {np.median(D):.3f}, max {D.max():.3f}")
wl = ac.pdist(lc, ac.tvd); wb = ac.pdist(BX, ac.tvd)
print(f"  Within-Langley ceramic spread  (n={len(lc)}): max {wl.max():.3f}")
print(f"  Within-Bondetti ceramic spread (n={len(BX)}): max {wb.max():.3f}")
try:
    rep = pd.read_csv(ac.OUT / "01_replicate_uncertainty.csv").total_variation.max()
    print(f"  Reference replicate discrepancy (Bondetti pure precursors): {rep:.3f}")
except FileNotFoundError:
    rep = np.nan
verdict = ("COMPARABLE" if D.min() <= max(wb.max(), wl.max()) else "DISCREPANT")
print(f"\n  READ: the closest between-study pair ({D.min():.3f}) is "
      f"{'within' if verdict=='COMPARABLE' else 'outside'} the within-study spread of either study.")
print("  Ceramic profiles from the two laboratories therefore sit in the same region of")
print("  composition space, but with no shared condition this CANNOT establish that the")
print("  Langley protocol reproduces Bondetti's. It establishes only that it is not")
print("  producing something qualitatively different. Treat as a weak positive control.")

banner("LEVEL 1  Does substrate affect APAA formation and amount?")
allrows = pd.read_csv("/home/claude/apaa/network/phd_material_experiments.csv")
heated = allrows[allrows.temperature_C.isin(["200", "350"])]
print("  Detection, by matched condition (all three materials at every condition):")
piv = heated.pivot_table(index=["temperature_C", "duration_h"], columns="material",
                         values="APAA_C18_detected", aggfunc="first")
print(piv.to_string())
print("\n  Normalised APAA-C18 quantity (Table 6.1; dimensionless):")
q = allrows[allrows.normalised_APAA_C18 != "NOT_DETECTED"].copy()
q["normalised_APAA_C18"] = q.normalised_APAA_C18.astype(float)
print(q.pivot_table(index=["temperature_C", "duration_h"], columns="material",
                    values="normalised_APAA_C18").to_string())
print("\n  Total APAA-C18 peak area (m/z 290, Appendix 6.4.5):")
L2 = allrows[allrows.APAA_C18_total_area != "NOT_APPLICABLE"].copy()
L2["APAA_C18_total_area"] = L2.APAA_C18_total_area.astype(float)
print(L2.pivot_table(index=["temperature_C", "duration_h"], columns="material",
                     values="APAA_C18_total_area").to_string())
print("\n  READ: formation is universal across all three materials at every heated condition")
print("  except 5 h/350 C, where all three degrade. AMOUNT is strongly material-dependent and")
print("  the ordering INVERTS with temperature: ceramic best at 200 C, granite best at 350 C.")
print("  NOTE the two quantity measures disagree in rank at 1 h/200 C (normalised puts granite")
print("  lowest at 0.41; raw peak area puts sandstone lowest). The normalisation divides by total")
print("  lipid concentration, so it is the more comparable of the two, but the discrepancy should")
print("  be resolved before either is published.")

banner("LEVEL 2  Does substrate alter relative isomer composition?")
mats = ["ceramic", "sandstone", "granite"]
print("  Mean A-I profile by material (heated, detected samples only, % of total):")
prof = {m: LX[(L.material == m).to_numpy()] for m in mats}
mt = pd.DataFrame({m: prof[m].mean(0) * 100 for m in mats}, index=ISO).T
mt["E/H"] = (mt.E / mt.H).round(2)
print(mt.round(2).to_string())

print("\n  Pairwise mean-profile distance (total variation):")
for i in range(3):
    for j in range(i + 1, 3):
        a, b = prof[mats[i]].mean(0), prof[mats[j]].mean(0)
        print(f"    {mats[i]:10s} vs {mats[j]:10s} {ac.tvd(a/a.sum(), b/b.sum()):.3f}")
print("\n  Within-material spread (max TVD), the noise floor for the above:")
for m in mats:
    P = prof[m]
    print(f"    {m:10s} n={len(P)}  max {ac.pdist(P, ac.tvd).max():.3f}")

print("\n  MATCHED-CONDITION contrasts (same T and h, materials differing only):")
for T, h in [("200", "1"), ("350", "1"), ("200", "5")]:
    sel = {m: LX[((L.material == m) & (L.temperature_C.astype(str) == T)
                  & (L.duration_h.astype(str) == h)).to_numpy()] for m in mats}
    if all(len(v) for v in sel.values()):
        print(f"    {T} C / {h} h:  cer-sst {ac.tvd(sel['ceramic'][0], sel['sandstone'][0]):.3f}   "
              f"cer-gra {ac.tvd(sel['ceramic'][0], sel['granite'][0]):.3f}   "
              f"sst-gra {ac.tvd(sel['sandstone'][0], sel['granite'][0]):.3f}")

print("\n  E/H by material and condition:")
eh = allrows[allrows.E_over_H != "NOT_APPLICABLE"].copy()
eh["E_over_H"] = eh.E_over_H.astype(float)
print(eh.pivot_table(index=["temperature_C", "duration_h"], columns="material",
                     values="E_over_H").to_string())
print("\n  Published reference means (Bondetti 2021): leafy plants 1.2, animal products 3.2,")
print("  cereals/fruits/non-leafy 5.3. Rapeseed oil is a single feedstock throughout.")

banner("VERDICT")
bw = max(np.median([ac.pdist(prof[m], ac.tvd).max() for m in mats if len(prof[m]) > 1]), 1e-9)
bt = np.median([ac.tvd(prof[mats[i]].mean(0), prof[mats[j]].mean(0))
                for i in range(3) for j in range(i + 1, 3)])
print(f"  median between-material distance : {bt:.3f}")
print(f"  median within-material spread    : {bw:.3f}")
print(f"  ratio                            : {bt/bw:.2f}")
print("\n  Substrate DOES shift the A-I distribution, but with n=3 per material and no")
print("  replication, the between-material signal is NOT separable from within-material")
print("  variation driven by temperature and duration. The design confounds material with")
print("  condition: each material appears once per condition, so material and condition")
print("  effects cannot be partitioned. The E/H spread from a SINGLE feedstock (rapeseed)")
print("  spanning 1.4 to 25.1 is the robust result and does not depend on that partition.")
print("\n  DEFENSIBLE CLAIM: within one analytical series and one feedstock, E/H ranges over")
print("  more than an order of magnitude across matrix and condition, exceeding the entire")
print("  published between-foodstuff range. NOT YET DEFENSIBLE: attributing that to lithology")
print("  specifically, which needs replication and a material x condition design.")
