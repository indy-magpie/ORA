# Reviewed laboratory profile analysis

Source commit 7566ffb1241b54a2b0483f4f8bf16b71e6e2396d generated the 16 CSVs in this directory. The two clean clones used the same eight tracked source/audit inputs (analysis/reviewed/inputs.sha256), with no cached outputs or local primary-file dependency. See analysis/reviewed/README.md for source-to-model transformations and inclusion decisions. Complete output digests are in outputs.sha256. From this directory run `sha256sum -c outputs.sha256`.

## Regeneration

In a new checkout at the source commit, from its root:

```sh
python3.12 -m venv /tmp/ora-repro-env
/tmp/ora-repro-env/bin/python -m pip install --only-binary=:all: -r analysis/reviewed/requirements.lock
/tmp/ora-repro-env/bin/python analysis/reviewed/check_numerics.py
/tmp/ora-repro-env/bin/python analysis/reviewed/run.py --root . --out /tmp/ora-repro-output
```

The first run installed the lock in a new CPython 3.12.14 environment; the second used a separately installed environment. The directory comparison was byte-identical. The repository records exact executed commands, versions, checks and exit statuses in workflow/logs/ORA-08-*.txt. Four numerical test cases cover invalid inputs, known simplex mixtures, holdout integrity, ordering and source anchors. There are no prior-stage file reads. A pre-existing output destination is rejected.

## Reading the outputs

S3_closure and laboratory_inclusion retain the eligibility trail. In reference.csv A–I are fractions of the C18 signal and the E/H ratio uses unrounded means. Reference distances and rapeseed_contrasts report TVD (0–1). The open/sealed comparison at 270 °C for one hour yields TVD 0.201798201798; an independent exact-fraction control uses the two printed S1A rows. This is a within-study descriptive comparison. Workup, detection and disputed treatment details are in the accepted audits.

food_profiles gives observed and predicted percentages plus observed minus M0 in percentage points. food_errors gives one TVD per food/model. weights gives the raw S3 values, conditional weights and two in-sample inverse solutions. fits includes the full-data fit and the excluded commodity for each fold. All 34 all-food calibration fits completed; none hit the coefficient bounds. Maximum difference in training mean loss across the three initializations was 0.0000074 TVD. This check does not guarantee a global optimum. The assumptions and seeds for scenarios, metrics, rounding, subset_comparisons, identifiability and reference_weight_ranges are fixed in the source README.

In a separate run of the archived 01 and 03-2 scripts on their selected frozen inputs, M0, row-held-out mean and normalized NNLS errors agree for all 39 foods to within 5 × 10⁻¹³ TVD (tolerance 10⁻⁹; 12-significant-digit CSV output). These calculations were reproduced in this environment. Evidence of the original historical run or its full environment remains unavailable. Group-held-out calibration, exact simplex TVD fits and uncertainty scenarios are results of the reviewed implementation. ORA-09 addresses their interpretation.

The field samples supply a checked join and missingness control. They are excluded from laboratory calibration. The four S3 closure warnings persist. Relative precursor weights depend on the three reported species and cannot recover absolute efficiencies, yields or missing components. The shared-input folds address obvious commodity relationships; their membership supplies no proof of independent sampling.
