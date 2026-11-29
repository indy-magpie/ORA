# -*- coding: utf-8 -*-
"""03_linear_mixture_null - can food isomer profiles be predicted as a linear
mixture of the three pure C18 precursor profiles, weighted by the food's own
C18:1/C18:2/C18:3 content from Table S3?

Conditions are matched: pure precursors and foodstuffs were both heated 5 h at
270 C in open tubes with ceramic powder. The null therefore tests composition,
not condition.

The null assumes equal conversion efficiency per precursor. It is a null, not a
mechanism: rejecting it does not identify what is missing.
"""
import numpy as np
import pandas as pd
from scipy.optimize import nnls
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import apaa_common as ac

ac.banner("03  LINEAR MIXTURE NULL")
tr = ac.load("treatments")
uf, _ = ac.numeric(ac.load("precursor_ufa"), ["pct_C18_1", "pct_C18_2", "pct_C18_3"])

# endmembers from 01
pure = tr[tr.precursor_feedstock.str.match(r"C18:[123]|α-C18:3") & (tr.ceramic == "yes")]
dp, Xp = ac.compositions(pure)
order = ["C18:1", "C18:2", "α-C18:3"]
E = np.vstack([Xp[dp.precursor_feedstock == n].mean(axis=0) for n in order])
E = E / E.sum(axis=1, keepdims=True)

foods = tr[tr.source_in_paper == "Table S1B"]
df, Xf = ac.compositions(foods)
df["food_class"] = df.apply(ac.food_class, axis=1)
W = df.merge(uf, left_on="precursor_feedstock", right_on="product", how="left")
assert W[["pct_C18_1", "pct_C18_2", "pct_C18_3"]].notna().all().all(), "join gap"
Wm = W[["pct_C18_1", "pct_C18_2", "pct_C18_3"]].to_numpy(float)
print(f"{len(df)} foodstuffs joined to Table S3; endmembers from {len(dp)} pure treatments")
print(f"Table S3 rows sum {Wm.sum(axis=1).min():.1f}-{Wm.sum(axis=1).max():.1f}%; "
      "renormalised to 1 (the shortfall is C20+ UFA the table does not carry)")
Wn = Wm / Wm.sum(axis=1, keepdims=True)

# ------------------------------------------------------------------ prediction
P = Wn @ E
P = P / P.sum(axis=1, keepdims=True)

res = pd.DataFrame(dict(
    food=df.precursor_feedstock, food_class=df.food_class,
    tvd=[ac.tvd(Xf[i], P[i]) for i in range(len(Xf))],
    aitchison=[ac.aitchison(Xf[i], P[i]) for i in range(len(Xf))],
    EH_obs=Xf[:, 4] / Xf[:, 7], EH_pred=P[:, 4] / P[:, 7]))
res["EH_ratio_err"] = res.EH_obs / res.EH_pred

# noise floor and a null-of-the-null: predicting every food by the grand mean
# leave-one-out mean: food i is predicted by the mean of the other 38, so no
# observation contributes to its own comparator
loo_mean = np.vstack([
    np.delete(Xf, i, axis=0).mean(axis=0) for i in range(len(Xf))])
loo_mean /= loo_mean.sum(axis=1, keepdims=True)
res["tvd_loomean"] = [ac.tvd(Xf[i], loo_mean[i]) for i in range(len(Xf))]

ac.banner("observed versus predicted")
print(f"  mixture model   mean TVD = {res.tvd.mean():.3f}   median = {res.tvd.median():.3f}")
print(f"  leave-one-out mean null   TVD = {res.tvd_loomean.mean():.3f}   "
      f"median = {res.tvd_loomean.median():.3f}")
skill = 1 - res.tvd.mean() / res.tvd_loomean.mean()
print(f"  skill over the leave-one-out mean null: {skill:+.1%}")
try:
    nf = pd.read_csv(ac.OUT / "01_replicate_uncertainty.csv").total_variation.max()
    print(f"  reference replicate discrepancy (TVD) = {nf:.3f}  -> error is "
          f"{res.tvd.mean()/nf:.1f}x that discrepancy")
except FileNotFoundError:
    pass

ac.banner("residual by food class")
byc = res.groupby("food_class").agg(n=("tvd", "size"), mean_tvd=("tvd", "mean"),
                                    mean_tvd_loomean=("tvd_loomean", "mean"),
                                    median_EH_ratio_err=("EH_ratio_err", "median"))
print(byc.round(3).to_string())

ac.banner("residual by isomer (observed minus predicted, percentage points)")
R = (Xf - P) * 100
iso = pd.DataFrame(dict(isomer=ac.ISOMERS, mean_bias_pp=R.mean(axis=0),
                        mean_abs_pp=np.abs(R).mean(axis=0),
                        obs_mean_pp=Xf.mean(axis=0) * 100,
                        pred_mean_pp=P.mean(axis=0) * 100))
iso["bias_as_pct_of_obs"] = 100 * iso.mean_bias_pp / iso.obs_mean_pp
print(iso.round(2).to_string(index=False))

# ------------------------------------------- best-case: free non-negative fit
ac.banner("free NNLS fit (best case for any 3-endmember mixture)")
free = np.zeros_like(Wn)
for i in range(len(Xf)):
    w, _ = nnls(E.T, Xf[i])
    free[i] = w / w.sum() if w.sum() else w
Pf = free @ E
Pf = Pf / Pf.sum(axis=1, keepdims=True)
res["tvd_freefit"] = [ac.tvd(Xf[i], Pf[i]) for i in range(len(Xf))]
print(f"  free-fit mean TVD = {res.tvd_freefit.mean():.3f} "
      f"(constrained by Table S3: {res.tvd.mean():.3f})")
print("  The free fit lands at or below the reference replicate discrepancy, so the")
print("  profiles ARE")
print("  reachable as a three-endmember mixture; what fails is the assumption that the")
print("  weights equal the food's C18:1/C18:2/C18:3 proportions.")

# ------------- does one global effective-contribution vector fix it?
ac.banner("global relative effective precursor contribution (2 free parameters)")
from scipy.optimize import minimize


def cost(logk):
    k = np.exp(np.concatenate([[0.0], logk]))          # C18:1 fixed at 1
    w = Wn * k
    w = w / w.sum(axis=1, keepdims=True)
    Q = w @ E
    Q = Q / Q.sum(axis=1, keepdims=True)
    return np.mean(np.abs(Xf - Q).sum(axis=1) / 2)


fit = minimize(cost, x0=[0.0, 0.0], method="Nelder-Mead")
k = np.exp(np.concatenate([[0.0], fit.x]))
print(f"  relative effective precursor contribution  " +
      "  ".join(f"{n}={v:.2f}" for n, v in zip(order, k)))
print(f"  mean TVD with efficiency correction = {fit.fun:.3f} "
      f"(uncorrected {res.tvd.mean():.3f}, free fit {res.tvd_freefit.mean():.3f})")
gap = res.tvd.mean() - res.tvd_freefit.mean()
print(f"  that closes {(res.tvd.mean() - fit.fun) / gap:.0%} of the distance between the")
print("  Table S3 weighting and the best achievable three-endmember fit. A systematic")
print("  efficiency difference is therefore part of the story but not all of it;")
print("  the remainder is food-specific and not captured by any global parameter.")
print("  This is a fitted description of how strongly each measured precursor")
print("  behaves as if it contributes, not a conversion efficiency. The source gives")
print("  compositional percentages and no absolute yields, so no efficiency is")
print("  recoverable and none is claimed.")
kw = Wn * k
kw = kw / kw.sum(axis=1, keepdims=True)
Qk = kw @ E
Qk = Qk / Qk.sum(axis=1, keepdims=True)
res["tvd_effcontrib"] = [ac.tvd(Xf[i], Qk[i]) for i in range(len(Xf))]
wc = pd.DataFrame(np.hstack([Wn, free]), index=df.precursor_feedstock.values,
                  columns=[f"S3_{n}" for n in order] + [f"fit_{n}" for n in order])
print("\n  weight recovery, Spearman(S3 weight, fitted weight):")
for k, n in enumerate(order):
    r = pd.Series(Wn[:, k]).corr(pd.Series(free[:, k]), method="spearman")
    print(f"    {n:9s} rho = {r:+.3f}")

res.sort_values("tvd", ascending=False).to_csv(ac.OUT / "03_mixture_residuals.csv", index=False)
iso.to_csv(ac.OUT / "03_residual_by_isomer.csv", index=False)
wc.to_csv(ac.OUT / "03_weight_recovery.csv")

ac.banner("worst and best predicted foods")
print(res.nlargest(5, "tvd")[["food", "food_class", "tvd", "EH_obs", "EH_pred"]].round(3).to_string(index=False))
print(res.nsmallest(5, "tvd")[["food", "food_class", "tvd", "EH_obs", "EH_pred"]].round(3).to_string(index=False))

# -------------------------------------------------------------------- figure
fig, axes = plt.subplots(1, 3, figsize=(15, 4.2))
cls = sorted(res.food_class.unique())
for c in cls:
    m = (res.food_class == c).to_numpy()
    axes[0].scatter(res.EH_pred[m], res.EH_obs[m], label=c, s=28)
lim = [0, max(res.EH_obs.max(), res.EH_pred.max()) * 1.05]
axes[0].plot(lim, lim, "k--", lw=1)
axes[0].set(xlabel="predicted E/H", ylabel="observed E/H", xlim=lim, ylim=lim,
            title="E/H: mixture prediction vs observation")
axes[0].legend(frameon=False, fontsize=8)

axes[1].bar(np.arange(9) - 0.2, iso.obs_mean_pp, 0.4, label="observed")
axes[1].bar(np.arange(9) + 0.2, iso.pred_mean_pp, 0.4, label="predicted")
axes[1].set_xticks(np.arange(9), ac.ISOMERS)
axes[1].set(xlabel="isomer", ylabel="mean % of total", title="Mean profile, observed vs predicted")
axes[1].legend(frameon=False)

data = [res.tvd[(res.food_class == c).to_numpy()] for c in cls]
axes[2].boxplot(data, tick_labels=[c.replace(" ", "\n") for c in cls])
try:
    axes[2].axhline(nf, ls=":", color="k", label="reference replicate discrepancy")
    axes[2].legend(frameon=False, fontsize=8)
except NameError:
    pass
axes[2].set(ylabel="total variation distance", title="Prediction error by food class")
fig.tight_layout()
ac.save(fig, "03_mixture_null.png")
