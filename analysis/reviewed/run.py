"""Regenerate the reviewed Bondetti analysis from eight digest-checked input tables."""
import argparse
import csv
from itertools import combinations, product
from pathlib import Path
from tempfile import TemporaryDirectory
import numpy as np

from inputs import LETTERS, ORDER, load
from models import close, clr, fit_coefficients, fold_group, normalized_nnls, simplex_fit, tv


def write(out, name, header, rows):
    with (out / name).open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(header.split())
        for row in rows:
            writer.writerow(format(value, ".12g") if isinstance(value, (float, np.floating))
                            else value for value in row)


def references(out, raw, pure_ids):
    reps = close(raw)
    end = reps.mean(axis=1)
    write(out, "reference.csv", "acid replicate_ids within_pair_TVD E_over_H " + " ".join(LETTERS),
          [(acid, "|".join(ids), tv(pair[0], pair[1]), mean[4]/mean[7], *mean)
           for acid, ids, pair, mean in zip(ORDER, pure_ids, reps, end, strict=True)])
    write(out, "reference_distances.csv", "first second TVD",
          [(ORDER[i], ORDER[j], tv(end[i], end[j])) for i,j in combinations(range(3), 2)])
    return end


def conditions(out, treatments, profiles):
    conditions_rows = []
    detected = []
    for r in treatments:
        if r["precursor_feedstock"] != "Rape seed oil" or r["ceramic"] != "yes":
            continue
        rid = r["treatment_id"]
        state = "open" if r["atmosphere"].startswith("air") else "sealed"
        x = profiles.get(("laboratory_treatment", rid))
        eh = ""
        if x is not None:
            eh = x[4]/x[7] if x[7] else ""
            detected.append((rid, int(r["temperature_C"]), int(r["duration_h"]), state, close(x)))
        conditions_rows.append((rid, r["temperature_C"], r["duration_h"], state, r["APAA_C18_detected"], eh))
    write(out, "rapeseed.csv", "treatment temperature_C duration_h tube C18_detected E_over_H", conditions_rows)
    paired = []
    for a,b in combinations(detected, 2):
        diffs = [label for label,i in [("temperature",1),("duration",2),("tube",3)] if a[i] != b[i]]
        if len(diffs) == 1:
            paired.append((a[0], b[0], diffs[0], tv(a[4], b[4])))
    write(out, "rapeseed_contrasts.csv", "first second varying_condition TVD", paired)


def predictions(x, w, end, names):
    groups = np.array([fold_group(n) for n in names])
    grouped = np.empty_like(x)
    calibrated = np.empty_like(x)
    diagnostics = []

    def fit(label, train):
        k, spread, boundary = fit_coefficients(x[train], w[train], end)
        loss = tv(x[train], close(w[train]*k) @ end).mean()
        diagnostics.append((label, int(train.sum()), *k, loss, spread, boundary))
        return k

    full_k = fit("full_data", np.ones(len(names), bool))
    for group in sorted(set(groups)):
        test = groups == group
        train = ~test
        k = fit(group, train)
        grouped[test] = x[train].mean(axis=0)
        calibrated[test] = close(w[test] * k) @ end
    inverse = np.array([simplex_fit(row, end) for row in x])
    nn = np.array([normalized_nnls(row, end) for row in x])
    estimates = {"M0": w @ end, "group_mean": grouped,
                 "row_mean": (x.sum(axis=0)-x)/(len(x)-1), "M1_heldout": calibrated,
                 "M1_full": close(w*full_k) @ end, "simplex_in_sample": inverse @ end,
                 "NNLS_in_sample": nn @ end}
    for label, y in estimates.items():
        if not np.allclose(y.sum(axis=1), 1) or np.min(y) < -1e-9:
            raise ValueError(f"Invalid predicted profile: {label}")
        if np.any(tv(x, estimates["simplex_in_sample"]) > tv(x,y)+1e-8) and label not in {"group_mean","row_mean"}:
            raise ValueError(f"Simplex optimum exceeds feasible loss: {label}")
    return groups, estimates, diagnostics, inverse, nn


def sensitivity(out, foods, xraw, wraw, refraw, end, estimates):
    reps, x, w = close(refraw), close(xraw), close(wraw)
    names = [r["precursor_feedstock"] for r in foods]
    rows, ranges = [], []
    for picks in product(range(2), repeat=3):
        alt = reps[np.arange(3), picks]
        fit = np.array([simplex_fit(row, alt) for row in x])
        ranges.append(fit)
        rows.append(("reference_choice", "".join(str(i+1) for i in picks), "TVD", len(x),
                     tv(x, w @ alt).mean(), tv(x, fit @ alt).mean()))
    gap = wraw.sum(axis=1) - 100
    aquatic = np.array([r["commodity_group"].startswith("Aquatic") for r in foods])
    comparisons = []
    for label, mask in [("all", np.ones(len(x), bool)), ("non_aquatic", ~aquatic),
                        ("within_1pp", abs(gap) <= 1), ("deficit_at_most_0.15pp", gap >= -0.150001)]:
        rows.append(("subset", label, "TVD", int(mask.sum()), tv(x[mask],w[mask]@end).mean(),
                     tv(x[mask],estimates["simplex_in_sample"][mask]).mean()))
        subset_names = [name for name, included in zip(names,mask) if included]
        if mask.all():
            refits = estimates
        else:
            _, refits, _, _, _ = predictions(x[mask],w[mask],end,subset_names)
        comparisons.append((label,int(mask.sum()),len(set(map(fold_group,subset_names))),
                            *(tv(x[mask],refits[m]).mean() for m in ("M0","group_mean","M1_heldout","simplex_in_sample"))))
    write(out,"subset_comparisons.csv","subset n groups M0 group_mean M1_heldout simplex_in_sample",comparisons)
    # Hypothetical unobserved fractions; do not identify the chemistry of missing mass.
    missing = np.where(gap < -0.150001, -gap / 100, 0)[:,None]
    for label, extra in zip((*ORDER, "uniform"), [*end, np.ones(9)/9], strict=True):
        y = (1-missing)*(w @ end) + missing*extra
        rows.append(("assumed_missing_component", label, "TVD", len(x), tv(x,y).mean(), ""))
    y = estimates["M0"]
    baseline = estimates["group_mean"]
    distances = {
        "TVD": tv, "Bray_Curtis": lambda a,b: np.abs(a-b).sum(axis=1)/(a+b).sum(axis=1),
        "Euclidean": lambda a,b: np.linalg.norm(a-b, axis=1),
        "Hellinger": lambda a,b: np.linalg.norm(np.sqrt(a)-np.sqrt(b),axis=1)/np.sqrt(2)}
    for dl in [0.00001, 0.0001, 0.0005, 0.001, 0.005]:
        distances[f"Aitchison_dl_{dl:g}"] = lambda a,b,delta=dl: np.linalg.norm(clr(a, delta)-clr(b, delta),axis=1)
    metric_rows = [(label, fn(x,y).mean(), fn(x,baseline).mean()) for label,fn in distances.items()]
    write(out,"metrics.csv","distance mean_M0 mean_heldout_group_mean",metric_rows)
    write(out,"scenarios.csv","scenario setting metric n mean_M0 mean_simplex",rows)
    spans = np.ptp(ranges, axis=0)
    write(out,"reference_weight_ranges.csv","product C18_1_range C18_2_range C18_3_range",
          [(n, *span) for n, span in zip(names, spans)])
    uniform_draws = []
    for seed in (20260811, 20260812):
        rng = np.random.default_rng(seed)
        def jitter(raw):
            return close(np.maximum(0, raw + rng.uniform(-0.05, 0.05, raw.shape)))
        for draw in range(250):
            ex = jitter(refraw).mean(axis=1)
            xp, wp = jitter(xraw), jitter(wraw)
            uniform_draws.append((seed,draw+1,tv(xp, wp @ ex).mean()))
    write(out,"rounding.csv","seed draw mean_M0_TVD",uniform_draws)
    s = np.linalg.svd(end[1:] - end[0], compute_uv=False)
    if s[-1] <= 1e-10:
        raise ValueError("Unidentifiable reference triangle")
    known = np.vstack((np.eye(3), [0.2,0.3,0.5], w))
    error = max(abs(simplex_fit(v@end,end)-v).max() for v in known)
    if error > 1e-7:
        raise ValueError("Known mixture recovery failed")
    write(out,"identifiability.csv","affine_s1 affine_s2 affine_condition max_synthetic_weight_error max_reference_weight_range",
          [(s[0],s[1],s[0]/s[1],error,spans.max())])


def run(root, out):
    treatments, profiles, foods, wraw, xraw, refraw, pure_ids = load(root)
    inclusion = []
    for r in treatments:
        rid = r["treatment_id"]
        key = ("laboratory_treatment", rid)
        if key not in profiles:
            reason = "C18 not detected" if r["APAA_C18_detected"] == "no" else "no arm-specific profile"
        elif r["source_in_paper"] == "Table S1B":
            reason = "mixture evaluation"
        elif r["precursor_feedstock"] == "Rape seed oil":
            reason = "condition comparison"
        else:
            reason = "pure reference"
        inclusion.append((rid, reason, profiles[key].sum() if key in profiles else ""))
    write(out,"laboratory_inclusion.csv","treatment profile_use raw_sum_pct",inclusion)
    write(out,"S3_closure.csv","product sum_pct outside_one_point",
          [(r["precursor_feedstock"],v.sum(),abs(v.sum()-100)>1) for r,v in zip(foods,wraw)])
    end = references(out, refraw, pure_ids)
    conditions(out, treatments, profiles)
    names = [r["precursor_feedstock"] for r in foods]
    w, x = close(wraw), close(xraw)
    groups, models, fits, inverse, nn = predictions(x,w,end,names)
    write(out, "fits.csv", "held_out n_train k1 k2 k3 train_M1_TVD start_loss_spread at_bound", fits)
    write(out, "food_errors.csv", "product treatment group S3_sum_pct " + " ".join(models),
          [(name, foods[i]["treatment_id"], groups[i], wraw[i].sum(), *(tv(x[i], y[i]) for y in models.values()))
           for i,name in enumerate(names)])
    write(out,"weights.csv","product raw_C18_1 raw_C18_2 raw_C18_3 conditional_1 conditional_2 conditional_3 simplex_1 simplex_2 simplex_3 nnls_1 nnls_2 nnls_3",
          [(name,*wraw[i],*w[i],*inverse[i],*nn[i]) for i,name in enumerate(names)])
    write(out, "food_profiles.csv", "product peak observed_pct M0_pct M1_heldout_pct M0_residual_pp",
          [(name, letter, 100*x[i,j], 100*models["M0"][i,j],100*models["M1_heldout"][i,j],
            100*(x[i,j]-models["M0"][i,j])) for i,name in enumerate(names) for j,letter in enumerate(LETTERS)])
    sensitivity(out, foods, xraw, wraw, refraw, end, models)
    print(f"{len(foods)} foods, {len(set(groups))} held-out groups, {len(profiles)} validated profiles")
    for model, pred in models.items():
        print(f"{model} mean TVD {tv(x,pred).mean():.9f}")
    print(f"{len(fits)} coefficient fits; boundary hits {sum(r[-1] for r in fits)}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    if args.out.exists():
        parser.error("Output directory already exists")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=args.out.parent) as tmp:
        stage = Path(tmp)/"results"
        stage.mkdir()
        run(args.root.resolve(), stage)
        stage.rename(args.out)


if __name__ == "__main__":
    main()
