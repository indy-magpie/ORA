# -*- coding: utf-8 -*-
"""01_pure_precursors - what do the three pure C18 UFAs actually produce?

All at 5 h, 270 C, open tube, with ceramic powder, in duplicate. C18:0 forms
nothing and is carried only as the saturated control.
"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import apaa_common as ac

ac.banner("01  PURE PRECURSORS")
tr = ac.load("treatments")
pure = tr[tr.precursor_feedstock.str.match(r"C18:\d|α-C18:3|a-C18:3") & (tr.ceramic == "yes")]
d, X = ac.compositions(pure)
d["precursor"] = d.precursor_feedstock
print(f"{len(pure)} pure-precursor treatments with ceramic; {len(d)} form APAAs")
print(f"  saturated control C18:0: "
      f"{(pure.APAA_C18_detected == 'no').sum()} treatments, no APAAs formed")

names = sorted(d.precursor.unique())
prof = {n: X[d.precursor == n] for n in names}

# ------------------------------------------------------ replicate uncertainty
ac.banner("replicate uncertainty (n=2 per precursor: 1 degree of freedom)")
rep_rows = []
for n in names:
    P = prof[n]
    per_iso = np.abs(P[0] - P[1]) * 100
    rep_rows.append(dict(precursor=n, n_replicates=len(P),
                         aitchison=ac.aitchison(P[0], P[1]),
                         total_variation=ac.tvd(P[0], P[1]),
                         max_isomer_diff_pp=per_iso.max(),
                         worst_isomer=ac.ISOMERS[int(per_iso.argmax())]))
rep = pd.DataFrame(rep_rows)
print(rep.to_string(index=False, float_format=lambda v: f"{v:.3f}"))
noise = rep.aitchison.max()
noise_tv = rep.total_variation.max()
print(f"\n  worst within-precursor replicate distance: aitchison={noise:.3f}, "
      f"total_variation={noise_tv:.3f}")
print("  NOTE: two replicates gives a range, not a variance. Treat as an order of")
print("  magnitude for the noise floor, nothing finer.")
print("  NOTE: the a-C18:3 Aitchison replicate distance is inflated by structural")
print("  zeros (replicate 2 reports A=0.0, B=0.0) passing through log-ratio zero")
print("  replacement. Total variation is the honest metric at this rounding.")

# -------------------------------------------------------- pairwise separation
ac.banner("pairwise separation between precursor mean profiles")
M = np.vstack([prof[n].mean(axis=0) for n in names])
M = M / M.sum(axis=1, keepdims=True)
sep = []
for i in range(len(names)):
    for j in range(i + 1, len(names)):
        a = ac.aitchison(M[i], M[j])
        t = ac.tvd(M[i], M[j])
        sep.append(dict(pair=f"{names[i]} vs {names[j]}", aitchison=a, total_variation=t,
                        SN_aitchison=a / noise, SN_total_variation=t / noise_tv))
sepdf = pd.DataFrame(sep)
print(sepdf.to_string(index=False, float_format=lambda v: f"{v:.3f}"))

# ------------------------------------------------------------- the A->I shift
ac.banner("mean profiles, % of total APAA-C18")
mean_tbl = pd.DataFrame(M * 100, index=names, columns=ac.ISOMERS).round(2)
mean_tbl["E/H"] = (mean_tbl.E / mean_tbl.H).round(2)
mean_tbl["E+F"] = (mean_tbl.E + mean_tbl.F).round(1)
mean_tbl["F+G+H"] = (mean_tbl.F + mean_tbl.G + mean_tbl.H).round(1)
print(mean_tbl.to_string())
print("\n  centre of mass along A->I (isomer index 1-9, abundance weighted):")
idx = np.arange(1, 10)
for n, row in zip(names, M):
    print(f"    {n:12s} {float((row * idx).sum()):.2f}")

mean_tbl.to_csv(ac.OUT / "01_precursor_mean_profiles.csv")
rep.to_csv(ac.OUT / "01_replicate_uncertainty.csv", index=False)
sepdf.to_csv(ac.OUT / "01_pairwise_separation.csv", index=False)

# -------------------------------------------------------------------- figure
fig, axes = plt.subplots(1, 2, figsize=(12, 4.4))
w = 0.26
xs = np.arange(9)
for k, n in enumerate(names):
    P = prof[n] * 100
    axes[0].bar(xs + (k - 1) * w, P.mean(axis=0), w, label=n,
                yerr=np.abs(P[0] - P[1]) / 2, capsize=2)
axes[0].set_xticks(xs, ac.ISOMERS)
axes[0].set_xlabel("APAA-C18 isomer")
axes[0].set_ylabel("% of total APAA-C18")
axes[0].set_title("Isomer profile by pure precursor\n(5 h, 270 °C, open, ceramic; bars = replicate half-range)")
axes[0].legend(frameon=False)

for n in names:
    axes[1].plot(xs, np.cumsum(prof[n].mean(axis=0)) * 100, marker="o", label=n)
axes[1].set_xticks(xs, ac.ISOMERS)
axes[1].set_xlabel("APAA-C18 isomer")
axes[1].set_ylabel("cumulative % through A→I")
axes[1].set_title("Cumulative distribution along A→I")
axes[1].legend(frameon=False)
axes[1].grid(alpha=0.3)
fig.tight_layout()
ac.save(fig, "01_pure_precursor_profiles.png")

print("\nread: unsaturation count moves mass from the E/F region toward F/G/H.")
print("The ordering is monotone in double-bond count, but the C18:1 profile is the")
print("odd one out: it is the only precursor with substantial mass below D.")
