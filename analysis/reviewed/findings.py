"""Generate the ORA-09 figure and summaries from accepted ORA-08 output bytes."""
import argparse
from collections import defaultdict
import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from inputs import read
from run import write

MANIFEST = "6a9b77c01bcc30e75885b5592f5b8eb1146613d9e764e6ad57ac52f3f84de044"


def generate(source, out):
    manifest = source/"outputs.sha256"
    if hashlib.sha256(manifest.read_bytes()).hexdigest() != MANIFEST:
        raise ValueError("Expected the accepted ORA-08 result manifest")
    for line in manifest.read_text().splitlines():
        digest, name = line.split(maxsplit=1)
        if hashlib.sha256((source/name).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Invalid result: {name}")
    foods = read(source/"food_errors.csv")
    subsets = read(source/"subset_comparisons.csv")
    scenarios = read(source/"scenarios.csv")
    rounding = read(source/"rounding.csv")
    models = ["M0","group_mean","M1_heldout"]
    groups = defaultdict(list)
    for row in foods:
        groups[row["group"]].append(row)
    weighting = []
    for model in [*models,"simplex_in_sample","NNLS_in_sample"]:
        values = [float(r[model]) for r in foods]
        group_means = [np.mean([float(r[model]) for r in rs]) for rs in groups.values()]
        weighting.append((model,len(foods),len(groups),np.mean(values),np.mean(group_means)))
    write(out,"weighting.csv","model n_foods n_groups food_weighted_TVD group_weighted_TVD",weighting)
    intervals = []
    for seed in sorted({r["seed"] for r in rounding}):
        vals = [float(r["mean_M0_TVD"]) for r in rounding if r["seed"] == seed]
        intervals.append((seed,len(vals),*np.quantile(vals,[.025,.5,.975])))
    write(out,"rounding_summary.csv","seed draws p025_mean_TVD median_mean_TVD p975_mean_TVD",intervals)
    ranges = []
    for block in ["reference_choice","assumed_missing_component"]:
        vals = [float(r["mean_M0"]) for r in scenarios if r["scenario"] == block]
        ranges.append((block,len(vals),min(vals),max(vals)))
    write(out,"scenario_ranges.csv","scenario count minimum_mean_M0_TVD maximum_mean_M0_TVD",ranges)
    data = [(r["product"],r["group"],float(r["group_mean"]),float(r["M1_heldout"])) for r in foods]
    write(out,"paired_food_errors.csv","product held_out_group mean_profile_TVD calibrated_TVD",data)
    subset_order = ["all","non_aquatic","within_1pp","deficit_at_most_0.15pp"]
    by_subset = {r["subset"]:r for r in subsets}
    write(out,"subset_errors.csv","subset foods groups M0 group_mean M1_heldout",
          [(key,by_subset[key]["n"],by_subset[key]["groups"],*(by_subset[key][m] for m in models))
           for key in subset_order])

    plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10,"axes.spines.top":False,
                         "axes.spines.right":False,"savefig.facecolor":"white"})
    fig, (left,right) = plt.subplots(1,2,figsize=(11.2,4.8),width_ratios=[1.25,1],layout="constrained")
    labels = ["All foods","Exclude aquatic","Within 1 point of 100%","Deficit ≤ 0.15 points"]
    palette = ["#9E4C20","#234B79","#178375"]
    symbols = ["s","^","o"]
    for y,key in enumerate(subset_order):
        values = [float(by_subset[key][m]) for m in models]
        left.plot([min(values),max(values)],[y,y],color="#c1c6ca",lw=2,zorder=1)
        for j,(value,color,marker) in enumerate(zip(values,palette,symbols)):
            label = ["Measured weights","Held-out mean","Calibrated weights"][j] if y == 0 else None
            left.scatter(value,y,color=color,marker=marker,s=68,label=label,zorder=3)
    left.set_yticks(range(4),[f"{lbl}\n{by_subset[key]['n']} foods" for lbl,key in zip(labels,subset_order)])
    left.set_ylim(3.5,-.55)
    left.set_xlim(.08,.14)
    left.set_xticks([.08,.09,.10,.11,.12,.13,.14])
    left.grid(axis="x",color="#e5e8ea",lw=.8)
    left.set_xlabel("Mean total variation distance")
    left.set_title("Prediction error across food subsets",loc="left",fontweight="bold",pad=14)
    left.legend(loc="upper left",bbox_to_anchor=(-.04,-.17),frameon=False,ncol=2,fontsize=9)
    maximum = np.ceil(10*max(max(x,y) for _,_,x,y in data))/10
    right.plot([0,maximum],[0,maximum],ls="--",color="#777",lw=1,label="Equal error")
    right.scatter([r[2] for r in data],[r[3] for r in data],color=palette[2],
                  edgecolors="white",linewidth=.55,s=40,alpha=.88)
    right.set(xlim=(0,maximum),ylim=(0,maximum),aspect="equal",
              xlabel="Held-out mean profile (TVD)",ylabel="Calibrated weights (TVD)")
    right.set_title("Paired errors for 39 foods",loc="left",fontweight="bold",pad=14)
    right.legend(frameon=False,loc="upper left",fontsize=9)
    fig.savefig(out/"prediction-errors.png",dpi=200)
    plt.close(fig)
    print(f"{len(foods)} paired foods; {len(groups)} holdout groups; {sum(y<x for _,_,x,y in data)} below equal error")
    print("Verified 16 accepted source tables and generated the subset, paired and sensitivity summaries.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--run",required=True,type=Path)
    parser.add_argument("--out",required=True,type=Path)
    args = parser.parse_args()
    if args.out.exists():
        parser.error("Output directory already exists")
    args.out.parent.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=args.out.parent) as tmp:
        stage = Path(tmp)/"results"
        stage.mkdir()
        generate(args.run, stage)
        stage.rename(args.out)


if __name__ == "__main__":
    main()
