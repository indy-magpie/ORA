# -*- coding: utf-8 -*-
"""02_reaction_environment - rapeseed oil only, one feedstock, conditions varied.

The paper reports that heating conditions have little influence on the isomeric
distribution (Kruskal-Wallis on duration p=1, on temperature p=0.78). This script
asks how large the condition effect is relative to the precursor effect measured
in 01, which is the comparison that matters if the distribution is to be used
diagnostically.
"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import apaa_common as ac

ac.banner("02  REACTION ENVIRONMENT (rapeseed oil, ceramic present)")
tr = ac.load("treatments")
rs = tr[(tr.precursor_feedstock == "Rape seed oil") & (tr.ceramic == "yes")].copy()
num, _ = ac.numeric(rs, ac.ISOMERS + ["temperature_C", "duration_h"])

# ------------------------------------------------------ formation / no formation
ac.banner("formation across the tested envelope")
grid = num[["temperature_C", "duration_h"]].assign(
    atmosphere=rs.atmosphere.values, formed=rs.APAA_C18_detected.values)
print(grid.sort_values(["atmosphere", "temperature_C", "duration_h"]).to_string(index=False))
lo_formed = grid.loc[grid.formed == "yes", "temperature_C"].min()
hi_null = grid.loc[grid.formed == "no", "temperature_C"].max()
print(f"\n  lowest temperature forming APAAs: {lo_formed:.0f} C")
print(f"  highest temperature not forming:  {hi_null:.0f} C")
print(f"  the threshold is bracketed only between {hi_null:.0f} and {lo_formed:.0f} C,")
print("  and only at 5 h. No duration other than 5 h was tested below 270 C, so the")
print("  time-temperature trade-off at the boundary is entirely unconstrained.")

d, X = ac.compositions(rs)
d, _ = ac.numeric(d, ["temperature_C", "duration_h"])
d["label"] = (d.temperature_C.astype(int).astype(str) + "C/"
              + d.duration_h.astype(int).astype(str) + "h/"
              + np.where(d.atmosphere.str.startswith("nitrogen"), "N2", "air"))
d["EH"] = X[:, 4] / X[:, 7]

# ------------------------------------------------------------- duration effect
ac.banner("duration at 270 C, sealed under N2 (1, 5, 10, 17 h)")
m = (d.temperature_C == 270) & d.atmosphere.str.startswith("nitrogen")
sub = d[m].sort_values("duration_h")
Xs = X[m.to_numpy()][np.argsort(d[m].duration_h.to_numpy())]
print(pd.DataFrame(Xs * 100, index=sub.label.values, columns=ac.ISOMERS).round(2).to_string())
D = ac.pdist(Xs, ac.tvd)
print(f"  max total-variation spread across the whole 1-17 h series: {D.max():.3f}")
print(f"  E/H across the series: {sub.EH.min():.2f} to {sub.EH.max():.2f}")

# ------------------------------------------------------------ atmosphere effect
ac.banner("sealed N2 versus open air, paired at 270 C")
pairs = []
for h in (1, 5):
    a = X[((d.temperature_C == 270) & (d.duration_h == h) & d.atmosphere.str.startswith("nitrogen")).to_numpy()]
    b = X[((d.temperature_C == 270) & (d.duration_h == h) & d.atmosphere.str.startswith("air")).to_numpy()]
    if len(a) and len(b):
        pairs.append(dict(duration_h=h, total_variation=ac.tvd(a[0], b[0]),
                          aitchison=ac.aitchison(a[0], b[0]),
                          EH_sealed=a[0][4] / a[0][7], EH_open=b[0][4] / b[0][7],
                          G_sealed_pp=a[0][6] * 100, G_open_pp=b[0][6] * 100))
pdf = pd.DataFrame(pairs)
print(pdf.to_string(index=False, float_format=lambda v: f"{v:.3f}"))

# ---------------------------------------------------------- temperature effect
ac.banner("temperature at 5 h, open air (200 / 250 / 270 C)")
m = (d.duration_h == 5) & d.atmosphere.str.startswith("air")
sub2 = d[m].sort_values("temperature_C")
X2 = X[m.to_numpy()][np.argsort(d[m].temperature_C.to_numpy())]
print(pd.DataFrame(X2 * 100, index=sub2.label.values, columns=ac.ISOMERS).round(2).to_string())
print(f"  200 C vs 270 C total variation: {ac.tvd(X2[0], X2[-1]):.3f}")
print(f"  E/H across 200-270 C: {sub2.EH.min():.2f} to {sub2.EH.max():.2f}")

# --------------------------------------- the comparison that actually matters
ac.banner("condition effect versus precursor effect")
env = ac.pdist(X, ac.tvd).max()
print(f"  widest total variation among rapeseed treatments (one feedstock): {env:.3f}")
try:
    prec = pd.read_csv(ac.OUT / "01_pairwise_separation.csv")
    print(f"  widest total variation between pure precursors:                 "
          f"{prec.total_variation.max():.3f}")
    print(f"  ratio: {env / prec.total_variation.max():.2f}")
except FileNotFoundError:
    print("  (run 01 first for the precursor comparison)")

print(f"\n  E/H for rapeseed oil alone spans {d.EH.min():.2f} to {d.EH.max():.2f}.")
print("  Published E/H reference means: leafy plants 1.2, animal products 3.2,")
print("  cereals/fruits/non-leafy 5.3. A single feedstock, varied only in")
print("  temperature and atmosphere, traverses all three diagnostic groups.")

out = d[["label", "temperature_C", "duration_h", "atmosphere", "EH"]].copy()
out[ac.ISOMERS] = (X * 100).round(2)
out.sort_values(["atmosphere", "temperature_C", "duration_h"]).to_csv(
    ac.OUT / "02_rapeseed_conditions.csv", index=False)
pdf.to_csv(ac.OUT / "02_atmosphere_pairs.csv", index=False)

# -------------------------------------------------------------------- figure
fig, axes = plt.subplots(1, 3, figsize=(15, 4.2), sharey=True)
xs = np.arange(9)
for lab, row in zip(sub.label, Xs):
    axes[0].plot(xs, row * 100, marker="o", label=lab)
axes[0].set_title("Duration, 270 °C, sealed N₂")
for lab, row in zip(sub2.label, X2):
    axes[1].plot(xs, row * 100, marker="o", label=lab)
axes[1].set_title("Temperature, 5 h, open air")
for h in (1, 5):
    for atm, style in (("nitrogen", "-o"), ("air", "--s")):
        mm = ((d.temperature_C == 270) & (d.duration_h == h)
              & d.atmosphere.str.startswith(atm)).to_numpy()
        if mm.any():
            axes[2].plot(xs, X[mm][0] * 100, style, label=f"{h}h {'N₂' if atm=='nitrogen' else 'air'}")
axes[2].set_title("Atmosphere, paired at 270 °C")
for a in axes:
    a.set_xticks(xs, ac.ISOMERS)
    a.set_xlabel("APAA-C18 isomer")
    a.legend(frameon=False, fontsize=8)
    a.grid(alpha=0.3)
axes[0].set_ylabel("% of total APAA-C18")
fig.suptitle("Rapeseed oil: one feedstock, isomer profile across reaction conditions", y=1.02)
fig.tight_layout()
ac.save(fig, "02_reaction_environment.png")
