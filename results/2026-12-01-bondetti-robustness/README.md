# Laboratory food-profile robustness package

**Figure 1. Prediction error for C18 isomer distributions.** The left panel shows mean total variation distance (TVD, unitless, range 0–1) across food profiles from Bondetti et al. Table S1B. Lower values indicate closer agreement. The measured-weight model uses each food's reported S3 proportions normalized over the three measured precursors. Calibrated weights and the comparator mean are trained on other commodity groups. Subset models and comparators are refitted within each subset. The final two subsets use the sum of the three displayed S3 percentages (100 ± 1 percentage point and deficit ≤ 0.15 points, respectively). In the right panel each point is one food; points below the diagonal have a smaller error under calibration. All 39 foods enter 33 held-out commodity groups. These descriptive points carry no population confidence interval. Source study: Bondetti et al. (2021), Archaeometry 63, 594–608, doi:10.1111/arcm.12631.

![Paired errors and sensitivity to the food subset](prediction-errors.png)

## Regeneration

Generating source commit b13d0cf88f25d2c48495708b61a1a408acc227b4. Use the ORA-08 CPython 3.12 lock under analysis/reviewed. From a clean checkout run:

```sh
MPLCONFIGDIR=/tmp/ora-plot-cache python analysis/reviewed/findings.py --run results/2026-12-01-bondetti-reviewed --out /tmp/bondetti-figure-new
```

The generator checks the accepted 16-table ORA-08 manifest before drawing. subset_errors.csv and paired_food_errors.csv contain the plotted data. weighting.csv adds an exploratory comparison of food-weighted and group-weighted means. The rounding and scenario CSVs summarize the prespecified scenarios. The source run retains every draw and condition. Rendered at 200 dpi (2240 × 960), with no manual figure edits. Clean regenerations in two directories produced identical summary tables and PNG bytes. See workflow/logs/ORA-09-*.txt. Fontconfig reported an unwritable system cache; the bundled DejaVu font rendered and both PNG hashes agreed.
