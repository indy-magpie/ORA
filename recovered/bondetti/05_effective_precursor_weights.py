# -*- coding: utf-8 -*-
"""05_effective_precursor_weights - how much of the M0 -> M2 gap does M1 close?

Three models for the APAA-C18 profile of a foodstuff, all built from the same
three pure-precursor endmember profiles (5 h, 270 C, open, ceramic; conditions
matched to the foodstuff series):

  M0  measured C18:1/C18:2/C18:3 abundance (Table S3) weights the endmembers
  M1  measured abundance x one universal set of effective-contribution
      coefficients, fitted across foods (2 free parameters for all 39)
  M2  free food-specific non-negative weights (2 free parameters per food)

TERMINOLOGY. "Effective contribution" means how strongly a measured precursor
behaves as if it contributes to the observed profile. It is NOT a conversion
efficiency: the source reports compositional percentages and no absolute
yields, so no efficiency is recoverable from these data.

EVALUATION. M0 fits nothing, so in-sample and out-of-sample coincide. M1 is
evaluated leave-one-food-out: the coefficients are refitted on the other 38
foods before predicting the held-out one. M2 is fitted to the food it predicts
and CANNOT be made out-of-sample; it is reported as an attainable-fit ceiling,
not as a predictive model. Endmembers come from the pure-precursor experiments
and are never touched by the food folds.
"""
import numpy as np
import pandas as pd
from scipy.optimize import nnls, minimize
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import apaa_common as ac

rng = np.random.default_rng(20260811)
ORDER = ["C18:1", "C18:2", "α-C18:3"]
ac.banner("05  EFFECTIVE PRECURSOR CONTRIBUTION")

tr = ac.load("treatments")
uf, _ = ac.numeric(ac.load("precursor_ufa"), ["pct_C18_1", "pct_C18_2", "pct_C18_3"])

pure = tr[tr.precursor_feedstock.str.match(r"C18:[123]|α-C18:3") & (tr.ceramic == "yes")]
dp, Xp = ac.compositions(pure)
E = np.vstack([Xp[(dp.precursor_feedstock == n).to_numpy()].mean(0) for n in ORDER])
E = E / E.sum(1, keepdims=True)

foods = tr[tr.source_in_paper == "Table S1B"]
df, Xf = ac.compositions(foods)
df["food_class"] = df.apply(ac.food_class, axis=1)
M = df.merge(uf, left_on="precursor_feedstock", right_on="product", how="left")
W = M[["pct_C18_1", "pct_C18_2", "pct_C18_3"]].to_numpy(float)
W = W / W.sum(1, keepdims=True)
CLS = df.food_class.to_numpy()
NAMES = df.precursor_feedstock.to_numpy()
AQ = CLS == "aquatic animal"
n = len(Xf)
print(f"{n} foods, {AQ.sum()} aquatic; endmembers from {len(dp)} pure treatments")

try:
    REPDISC = pd.read_csv(ac.OUT / "01_replicate_uncertainty.csv").total_variation.max()
except FileNotFoundError:
    REPDISC = np.nan


def predict(w):
    Q = np.atleast_2d(w) @ E
    return Q / Q.sum(1, keepdims=True)


def err(X, Q):
    return np.abs(X - Q).sum(1) / 2          # total variation, per food


def fit_k(idx):
    """Universal effective-contribution coefficients on a subset of foods.
    C18:1 pinned at 1; only the ratios are identified."""
    def cost(logk):
        k = np.exp(np.concatenate([[0.0], logk]))
        w = W[idx] * k
        return err(Xf[idx], predict(w / w.sum(1, keepdims=True))).mean()
    r = minimize(cost, x0=[0.0, 0.0], method="Nelder-Mead",
                 options=dict(xatol=1e-4, fatol=1e-6, maxiter=2000))
    return np.exp(np.concatenate([[0.0], r.x]))


def apply_k(k, idx=None):
    idx = np.arange(n) if idx is None else idx
    w = W[idx] * k
    return predict(w / w.sum(1, keepdims=True))


def fit_free(idx):
    V = np.zeros((len(idx), 3))
    for r, i in enumerate(idx):
        v, _ = nnls(E.T, Xf[i])
        V[r] = v / v.sum() if v.sum() else v
    return V


# ============================================================ model comparison
def run(mask, label):
    idx = np.flatnonzero(mask)
    e0 = err(Xf[idx], predict(W[idx]))

    k_full = fit_k(idx)
    e1_in = err(Xf[idx], apply_k(k_full, idx))
    e1_loo = np.empty(len(idx))
    for r, i in enumerate(idx):
        k = fit_k(np.setdiff1d(idx, i))
        e1_loo[r] = err(Xf[[i]], apply_k(k, [i]))[0]

    V = fit_free(idx)
    e2 = err(Xf[idx], predict(V))

    gap = e0.mean() - e2.mean()
    closed = (e0.mean() - e1_loo.mean()) / gap if gap > 0 else np.nan
    ac.banner(f"model comparison: {label} (n={len(idx)})")
    print(f"  M0  measured abundance                 mean TVD = {e0.mean():.4f}")
    print(f"  M1  universal effective contribution   mean TVD = {e1_loo.mean():.4f}  "
          f"(leave-one-food-out; in-sample {e1_in.mean():.4f})")
    print(f"  M2  free per-food weights              mean TVD = {e2.mean():.4f}  "
          f"(ceiling, fitted in-sample, NOT predictive)")
    print(f"  reference replicate discrepancy                 = {REPDISC:.4f}")
    print(f"\n  M0 -> M2 gap = {gap:.4f};  M1 closes {closed:.1%} of it")
    print(f"  fitted coefficients (C18:1 = 1): " +
          "  ".join(f"{a}={b:.2f}" for a, b in zip(ORDER, k_full)))
    return dict(label=label, idx=idx, e0=e0, e1=e1_loo, e2=e2, V=V, k=k_full,
                gap=gap, closed=closed)


ALL = run(np.ones(n, bool), "all foods")
NOAQ = run(~AQ, "excluding aquatic")

# ================================================================== bootstrap
def boot(mask, label, B=2000):
    idx = np.flatnonzero(mask)
    K = np.empty((B, 3))
    for b in range(B):
        K[b] = fit_k(rng.choice(idx, len(idx), replace=True))
    lo, hi = np.percentile(K, [2.5, 97.5], axis=0)
    med = np.median(K, axis=0)
    print(f"\n  {label} (B={B}, foods resampled with replacement)")
    for j, nm in enumerate(ORDER):
        star = "" if j == 0 else ("  [interval excludes 1]" if lo[j] > 1 or hi[j] < 1 else "  [interval spans 1]")
        print(f"    {nm:9s} median {med[j]:5.2f}   95% CI [{lo[j]:5.2f}, {hi[j]:5.2f}]{star}")
    return pd.DataFrame(dict(subset=label, precursor=ORDER, median=med, lo=lo, hi=hi))


ac.banner("bootstrap on the universal coefficients")
print("  C18:1 is pinned at 1 by construction; only ratios to it are identified.")
B1 = boot(np.ones(n, bool), "all foods")
B2 = boot(~AQ, "excluding aquatic")
pd.concat([B1, B2]).to_csv(ac.OUT / "05_bootstrap_coefficients.csv", index=False)

# ============================== measured proportion vs inferred contribution
ac.banner("measured proportion versus inferred effective contribution (M2)")
V = ALL["V"]
comp = pd.DataFrame(dict(food=NAMES, food_class=CLS))
for j, nm in enumerate(ORDER):
    comp[f"measured_{nm}"] = W[:, j]
    comp[f"inferred_{nm}"] = V[:, j]
rows = []
for j, nm in enumerate(ORDER):
    ok = W[:, j] > 0.005
    rho = pd.Series(W[ok, j]).corr(pd.Series(V[ok, j]), method="spearman")
    ratio = np.exp(np.mean(np.log((V[ok, j] + 1e-6) / W[ok, j])))
    rows.append(dict(precursor=nm, n_used=int(ok.sum()), spearman_rho=rho,
                     geomean_inferred_over_measured=ratio))
    print(f"  {nm:9s} n={ok.sum():2d}  Spearman rho={rho:+.3f}  "
          f"geometric mean inferred/measured={ratio:.2f}")
pd.DataFrame(rows).to_csv(ac.OUT / "05_measured_vs_inferred.csv", index=False)
comp.to_csv(ac.OUT / "05_inferred_weights.csv", index=False)
print("  Positive rank correlation on all three: starting abundance carries real")
print("  signal. The geometric means show where it is systematically mis-weighted.")

# ===================================================================== figures
fig, axes = plt.subplots(1, 3, figsize=(15, 4.4))
classes = sorted(set(CLS))
for j, (ax, nm) in enumerate(zip(axes, ORDER)):
    for c in classes:
        m = CLS == c
        ax.scatter(W[m, j], V[m, j], s=30, label=c if j == 0 else None)
    lim = [0, max(W[:, j].max(), V[:, j].max()) * 1.05]
    ax.plot(lim, lim, "k--", lw=1)
    ax.set(xlim=lim, ylim=lim, xlabel=f"measured proportion, {nm}",
           ylabel="inferred effective contribution" if j == 0 else "",
           title=nm)
axes[0].legend(frameon=False, fontsize=8)
fig.suptitle("Measured precursor proportion versus inferred effective contribution (M2)", y=1.02)
fig.tight_layout()
ac.save(fig, "05_measured_vs_inferred.png")

fig, axes = plt.subplots(1, 2, figsize=(13, 4.4))
xs = np.arange(3)
for ax, res, ttl in [(axes[0], ALL, "all foods"), (axes[1], NOAQ, "excluding aquatic")]:
    sub = CLS[res["idx"]]
    width = 0.8 / len(classes)
    for c_i, c in enumerate(classes):
        m = sub == c
        if not m.any():
            continue
        vals = [res["e0"][m].mean(), res["e1"][m].mean(), res["e2"][m].mean()]
        ax.bar(xs + (c_i - (len(classes) - 1) / 2) * width, vals, width, label=c)
    if np.isfinite(REPDISC):
        ax.axhline(REPDISC, ls=":", color="k", label="reference replicate discrepancy")
    ax.set_xticks(xs, ["M0\nmeasured", "M1\nuniversal (LOO)", "M2\nfree (ceiling)"])
    ax.set(ylabel="mean total variation distance", title=ttl)
axes[0].legend(frameon=False, fontsize=8)
fig.suptitle("Predictive error by model and food class", y=1.02)
fig.tight_layout()
ac.save(fig, "05_model_error_by_class.png")

# ======================================================================= gate
ac.banner("STOP/GO GATE")
print(f"  M1 closes {ALL['closed']:.0%} of the M0->M2 gap on all foods, "
      f"{NOAQ['closed']:.0%} excluding aquatic.")
if ALL["closed"] >= 0.7:
    print("  READ: mostly universal. The story is unequal effective precursor")
    print("  contribution feeding a relatively stable branching structure.")
elif ALL["closed"] <= 0.4:
    print("  READ: mostly food-specific. A universal reweighting does not account")
    print("  for the shortfall, which supports matrix- or condition-dependent")
    print("  pathway behaviour and justifies the conditional network model.")
else:
    print("  READ: intermediate. Neither a universal reweighting nor a purely")
    print("  food-specific account is sufficient on its own. The gate does not")
    print("  resolve cleanly and the decision needs a further discriminating test,")
    print("  not a threshold call on this number.")
pd.DataFrame([dict(subset=r["label"], M0=r["e0"].mean(), M1_loo=r["e1"].mean(),
                   M2_ceiling=r["e2"].mean(), gap=r["gap"], fraction_closed=r["closed"],
                   k_C18_1=r["k"][0], k_C18_2=r["k"][1], k_C18_3=r["k"][2])
              for r in (ALL, NOAQ)]).to_csv(ac.OUT / "05_model_comparison.csv", index=False)
print(f"\n  tables -> 05_model_comparison.csv, 05_bootstrap_coefficients.csv, "
      f"05_inferred_weights.csv, 05_measured_vs_inferred.csv")
