ORA-09 · attempt 1 · fresh_context · pass
Base 8eb3feb6694b92b311b0e543fde814a986f5a28c; candidate 928beb249dd3766a30c6792159d1da5d8295d0ad; generating source b13d0cf.
75675ed8b6526135a8277f182421c126b4d294123acd0efc6b2cbb55be615c25  analysis/reviewed/findings.py
7144a377438d396813bb71925000542b4878a286f01c823ff195885c189d7cda  docs/findings-bondetti.md
159e41cbcdb3627449475d5efe73a80d902a1c916f15ce331655edce1fa0d185  results/2026-12-01-bondetti-robustness/README.md
83a0d6047056022bfb4abf0f599b8f6dd2b59d27c590b921d1ca4a4a7bd50b80  results/2026-12-01-bondetti-robustness/outputs.sha256
486b2ac90d5d3119924b0e969e07b952d1069b7871d5887c78abab1817a36437  results/2026-12-01-bondetti-robustness/paired_food_errors.csv
aa110dca4cdeab11078111a1810c5126a5475e6e50f1992205a293548bbb8d01  results/2026-12-01-bondetti-robustness/prediction-errors.png
c34d02096c42ce45fc15bfb13f701152da132bcb91e887a8a878a0b0bd97a7fa  results/2026-12-01-bondetti-robustness/rounding_summary.csv
1617e9c2a29acc05891a6df6cf4c99750e1147fbbcd39e91c2cd6dab45b9858e  results/2026-12-01-bondetti-robustness/scenario_ranges.csv
698dc2e2a6579e197d61c6419ab0c49bc6199820e1112068d3e2a5a8dcdd3d3d  results/2026-12-01-bondetti-robustness/subset_errors.csv
1b2bbb4565a40d1547930921b2f39f82cc5edb8f51f648a38bbae53c8a86463f  results/2026-12-01-bondetti-robustness/weighting.csv
a41f525b8f69c56dc14fa57475d8a4325770c1aabce626ad3a18341dcb6da1be  workflow/logs/ORA-09-1.txt
033a8d321c8cf0f3b2289b6b1142f0b3348e9cd125afb5c73bd6b1bc91c1143d  workflow/logs/ORA-09-2.txt
740418f3880e8b122cfa11ebead63d742afa2d2c8ea7dfdb9003773bf9975e77  workflow/logs/ORA-09-3.txt
df739f2ca24d15547f2591729fc1ac3a1935e42a9d55a4650e416d8f0588f322  workflow/logs/ORA-09-4.txt
fd589d0e54ed695fe1f6c01f697cd9bb3a2ce2b00ad9e4a162ab914727821730  workflow/logs/ORA-09-5.txt

## ORA-09-C1
Pass. The reviewer read the pre-fit analysis design, primary JATS and DOCX and independently recomputed the key quantities from S1A, S1B and S3. Verified 39 foods, 33 holdout groups, 20/39 calibration wins, four subsets, eight reference choices, four omitted-component scenarios, five zero replacements and both rounding seeds. Equal-group aggregation is marked exploratory.

## ORA-09-C2
Pass. In an independent clean clone the reviewer reproduced all 16 numerical source tables and all six figure-package outputs byte for byte, inspected the 2240 × 960 image, and verified the caption, units and per-food denominator.

## ORA-09-C3
Pass. The three average errors were independently reproduced as 0.133515106650 (measured weights), 0.099473310449 (group-held-out calibration) and 0.091664878842 (group-held-out mean). The memo distinguishes predictive error and in-sample reconstruction and limits inference to the measured relative profiles. The two reference preparations, potential dependencies and unknown S3 coverage preclude population or mechanistic interpretation.

The reviewer ran recovery and workflow checks, git diff --check, numerical controls, run.py, findings.py, manifest hash checks and independent primary-source calculations. All exited zero. This is a separate computational review of existing experimental records.
