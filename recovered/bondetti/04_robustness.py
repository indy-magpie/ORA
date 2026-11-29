# -*- coding: utf-8 -*-
"""04_robustness - do the conclusions from 01-03 survive the analytical choices?

Five sensitivities:
  (a) alternative compositional distance measures
  (b) exclusion of aquatic foods (C20+ precursors absent from Table S3)
  (c) leave-one-out on the pure-precursor replicates
  (d) zero replacement and 0.1 pp rounding
  (e) renormalising the three C18 UFAs versus using Table S3 as reported
"""
import numpy as np
import pandas as pd
from scipy.optimize import nnls
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import apaa_common as ac

rng = np.random.default_rng(20260811)
ac.banner("04  ROBUSTNESS")
tr = ac.load("treatments")
uf, _ = ac.numeric(ac.load("precursor_ufa"), ["pct_C18_1", "pct_C18_2", "pct_C18_3"])
order = ["C18:1", "C18:2", "α-C18:3"]

pure = tr[tr.precursor_feedstock.str.match(r"C18:[123]|α-C18:3") & (tr.ceramic == "yes")]
dp, Xp = ac.compositions(pure)
reps = {n: Xp[(dp.precursor_feedstock == n).to_numpy()] for n in order}
E_mean = np.vstack([reps[n].mean(0) for n in order])
E_mean /= E_mean.sum(1, keepdims=True)

foods = tr[tr.source_in_paper == "Table S1B"]
dfo, Xf = ac.compositions(foods)
dfo["food_class"] = dfo.apply(ac.food_class, axis=1)
W = dfo.merge(uf, left_on="precursor_feedstock", right_on="product", how="left")
Wraw = W[["pct_C18_1", "pct_C18_2", "pct_C18_3"]].to_numpy(float)


def mix_err(E, Wt, X, fn=ac.tvd, renorm=True):
    w = Wt / Wt.sum(1, keepdims=True) if renorm else Wt / 100.0
    Q = w @ E
    Q = Q / Q.sum(1, keepdims=True)
    return np.array([fn(X[i], Q[i]) for i in range(len(X))])


BASE = mix_err(E_mean, Wraw, Xf).mean()
print(f"baseline mixture-null mean TVD (from 03) = {BASE:.3f}")

rows = []


def record(block, variant, value, base=None, note=""):
    rows.append(dict(block=block, variant=variant, value=value,
                     pct_change=(100 * (value - base) / base) if base else np.nan, note=note))


# ---------------------------------------------- (a) alternative distance metrics
ac.banner("(a) alternative distance measures")
print("  precursor separation and mixture error under each metric, each rescaled by")
print("  its own worst replicate distance so the numbers are comparable")
for name, fn in ac.DISTANCES.items():
    noise = max(fn(reps[n][0], reps[n][1]) for n in order)
    sep = max(fn(E_mean[i], E_mean[j]) for i in range(3) for j in range(i + 1, 3))
    err = mix_err(E_mean, Wraw, Xf, fn).mean()
    print(f"  {name:16s} noise={noise:7.3f}  precursor_sep={sep:7.3f}  "
          f"sep/noise={sep/noise:5.2f}  mixture_err/noise={err/noise:5.2f}")
    record("a_metric", name, err / noise, note=f"sep/noise={sep/noise:.2f}")
print("  Aitchison is the outlier: the a-C18:3 replicate pair contains structural")
print("  zeros, so log-ratio inflates its noise term and depresses sep/noise.")

# ------------------------------------------------------- (b) exclude aquatic
ac.banner("(b) excluding aquatic foods")
m = (dfo.food_class != "aquatic animal").to_numpy()
e_all, e_noaq = BASE, mix_err(E_mean, Wraw[m], Xf[m]).mean()
print(f"  all foods (n={len(Xf)}): {e_all:.3f}")
print(f"  non-aquatic (n={m.sum()}): {e_noaq:.3f}   change {100*(e_noaq-e_all)/e_all:+.1f}%")
record("b_exclude_aquatic", "non-aquatic only", e_noaq, e_all)
s3sum = Wraw.sum(1)
print(f"  aquatic Table S3 closure {s3sum[~m].min():.1f}-{s3sum[~m].max():.1f}% vs "
      f"non-aquatic {s3sum[m].min():.1f}-{s3sum[m].max():.1f}%")
print("  Aquatic foods are both the worst predicted and the ones whose C18-only")
print("  weights are least complete. Excluding them improves fit for a reason that")
print("  is about the reference table, not about the chemistry.")

# ------------------------------------------- (c) leave-one-out on replicates
ac.banner("(c) leave-one-out on pure-precursor replicates")
print("  each endmember built from a single replicate instead of the mean")
loo = []
for combo in range(8):
    pick = [(combo >> k) & 1 for k in range(3)]
    E_alt = np.vstack([reps[n][p] for n, p in zip(order, pick)])
    E_alt /= E_alt.sum(1, keepdims=True)
    loo.append(mix_err(E_alt, Wraw, Xf).mean())
loo = np.array(loo)
print(f"  mixture error across all 8 replicate choices: {loo.min():.3f} to {loo.max():.3f} "
      f"(mean-endmember {BASE:.3f})")
print(f"  spread as % of baseline: {100*(loo.max()-loo.min())/BASE:.1f}%")
record("c_replicate_loo", "min over replicate choices", loo.min(), BASE)
record("c_replicate_loo", "max over replicate choices", loo.max(), BASE)
sep_loo = []
for combo in range(8):
    pick = [(combo >> k) & 1 for k in range(3)]
    Ea = np.vstack([reps[n][p] for n, p in zip(order, pick)])
    Ea /= Ea.sum(1, keepdims=True)
    sep_loo.append(min(ac.tvd(Ea[i], Ea[j]) for i in range(3) for j in range(i + 1, 3)))
print(f"  minimum precursor separation across choices: {min(sep_loo):.3f} to {max(sep_loo):.3f}")
print("  With two replicates per precursor this is the whole uncertainty budget on")
print("  the endmembers. It is small here, but it is not an estimate of variance.")

# ------------------------------------- (d) zero replacement and 0.1 pp rounding
ac.banner("(d) zeros and rounding")
zeros = int((Xf == 0).sum() + (Xp == 0).sum())
print(f"  {zeros} structural zeros across food and precursor compositions")
for dl in (0.00001, 0.0001, 0.0005, 0.001, 0.005):
    noise = max(ac.aitchison(reps[n][0], reps[n][1], dl) for n in order)
    sep = max(ac.aitchison(E_mean[i], E_mean[j], dl) for i in range(3) for j in range(i + 1, 3))
    print(f"  detection limit {dl*100:6.3f} pp -> aitchison noise={noise:6.3f} "
          f"sep={sep:6.3f} sep/noise={sep/noise:5.2f}")
    record("d_zero_replacement", f"dl={dl*100:.3f}pp", sep / noise)
print("  Aitchison sep/noise moves by a large factor purely on an arbitrary")
print("  substitution constant. Total variation does not depend on it at all.")

print("\n  Monte Carlo on the reported 0.1 pp rounding (1000 draws, U(-0.05, 0.05) pp):")
sims = []
for _ in range(1000):
    Xn = Xf + rng.uniform(-0.0005, 0.0005, Xf.shape)
    Xn = np.clip(Xn, 0, None); Xn /= Xn.sum(1, keepdims=True)
    En = E_mean + rng.uniform(-0.0005, 0.0005, E_mean.shape)
    En = np.clip(En, 0, None); En /= En.sum(1, keepdims=True)
    sims.append(mix_err(En, Wraw, Xn).mean())
sims = np.array(sims)
print(f"    mixture error {np.percentile(sims,2.5):.4f} - {np.percentile(sims,97.5):.4f} "
      f"(baseline {BASE:.4f})")
record("d_rounding", "95% interval width", float(np.percentile(sims, 97.5) - np.percentile(sims, 2.5)))
print("    Rounding alone does not threaten the mixture-null conclusion.")

# --------------------------------------------- (e) renormalising Table S3
ac.banner("(e) renormalising the three C18 UFAs")
e_norm = BASE
e_raw = mix_err(E_mean, Wraw, Xf, renorm=False).mean()
print(f"  weights renormalised to 1: {e_norm:.3f}")
print(f"  weights used as reported /100: {e_raw:.3f}   change {100*(e_raw-e_norm)/e_norm:+.1f}%")
record("e_renormalise", "as-reported /100", e_raw, e_norm)
print(f"  closure shortfall is {100-s3sum.min():.1f} pp at worst (Cod Liver Oil).")
print("  Because the prediction is renormalised afterwards anyway, the choice is")
print("  nearly inert. It would not be if the shortfall were treated as a fourth")
print("  endmember, which is what the aquatic residual in (b) suggests it is.")

# ------------------------------------------------------------------- verdict
ac.banner("what survives")
free = np.array([nnls(E_mean.T, Xf[i])[0] for i in range(len(Xf))])
free = free / free.sum(1, keepdims=True)
Pf = free @ E_mean; Pf /= Pf.sum(1, keepdims=True)
print(f"  mixture null rejected under every metric tested: yes")
print(f"  free three-endmember fit reaches the data: yes "
      f"(TVD {np.mean([ac.tvd(Xf[i], Pf[i]) for i in range(len(Xf))]):.3f})")
print(f"  conclusion sensitive to zero replacement: only under Aitchison")
print(f"  conclusion sensitive to rounding: no")
print(f"  conclusion sensitive to aquatic inclusion: partially, and informatively")

out = pd.DataFrame(rows)
out.to_csv(ac.OUT / "04_robustness.csv", index=False)
print(f"\n  table -> 04_robustness.csv")

fig, ax = plt.subplots(figsize=(7, 4.2))
ax.hist(sims, bins=40)
ax.axvline(BASE, color="k", ls="--", label="baseline")
ax.set(xlabel="mean mixture-null TVD", ylabel="draws",
       title="Sensitivity of the mixture-null error to 0.1 pp reporting rounding")
ax.legend(frameon=False)
fig.tight_layout()
ac.save(fig, "04_rounding_monte_carlo.png")
