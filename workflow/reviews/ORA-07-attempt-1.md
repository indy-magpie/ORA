ORA-07 · attempt 1 · fresh_context · pass
Baseline 576de1482521049adcbec025859360c97eebdc6c
Candidate a2e08b05bd15b3e128532ca45c7285534960e049
98a56cd63551a4529ac48dd18d8f6775dacca0828bc2a0f28c96a1fb8f5dc15c  analysis/plan.md
83a2f4e6f4e93ae415f23e8111a76f7c406d42ab929ccbd9c99e6fbcffa98d89  docs/audits/ORA-07-code-review.md
df739f2ca24d15547f2591729fc1ac3a1935e42a9d55a4650e416d8f0588f322  workflow/logs/ORA-07-1.txt
fd589d0e54ed695fe1f6c01f697cd9bb3a2ce2b00ad9e4a162ab914727821730  workflow/logs/ORA-07-2.txt
122675dccb7dcfb542da5ac7694edba581d4a5758050e42187fd4bc657b293a1  workflow/logs/ORA-07-3.txt
fab791ae8cee3281d2dce9d2aa920fde097f4e1eccd158145ad6004cc7cff31b  workflow/logs/ORA-07-4.txt

## ORA-07-C1
Pass. The reviewer matched all eleven recovered script hashes, verified both variant pairs, path search and each dependency on prior outputs, including those of the separately scoped integration bridge.

## ORA-07-C2
Pass. The reviewer diffed the two 03 implementations and verified the (N−1)/N comparator identity with exact fractions on all 39 recovered S1B rows.

## ORA-07-C3
Pass. The reviewer inspected the proposed run order, grouping, zero handling, solver objectives and failure checks. Exact-fraction calculations reproduced closure invariance for both weight scalings on all 39 joined foods. The reviewer reran python scripts/verify_recovery.py, python scripts/check_workflow.py check, sha256sum --check on log 4 and Python CSV/Fraction assertions. All exited zero. This was a code audit. Source accuracy and full-pipeline execution remain unchecked. For ORA-12 the archived bridge's hard-coded claim of no shared temperature conflicts with the recovered CSVs at 200 C/5 h.
