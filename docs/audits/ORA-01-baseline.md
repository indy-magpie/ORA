# ORA-01 baseline audit

The queue started at 062dc76497e7f7355ca2b878836d122783d17c50. Comparison with the scaffold at c41c665288ef591b2dd0b7cadad17fd399db3752 found identical recovered files, inventories, October QA results and five reviewed-table templates. The recovery verifier matched all 38 files to the inventory. See workflow/logs/ORA-01-{1,2}.txt for the commands, headers and results.

## What the checkout contains

The four CSV identities in recovered/bondetti/MANIFEST.v1.0.txt select 51 field records, 657 isomer records, 39 precursor records and 75 treatments. Only treatments-1 matches the last digest. The 59-row unsuffixed table and other 75-row variant remain separate. These counts describe records. Experimental independence awaits primary-source checking.

The recovered/network/ tables contain competing snapshots (21/37 compounds, 20/32 reactions, 27/53/57 evidence rows). Their suffixes do not identify a release. README-4.md contains conflicting historical accounts of intermediate isolation. The 12 entries in the integration freeze comparison include three matches, three mismatches and six missing files. The historical workbook includes placeholder references. All remain leads.

Each reviewed CSV has its original header and zero data rows. The reference table records access, the compound and reaction tables record identity and participants, and the observation and evidence tables carry source locators. OBS requires an experimental unit, original value, unit and missingness assessment. EVD links a subject and REF, with OBS required for reported experimental evidence. Author interpretation and project hypothesis have separate assertion types. Legacy locators must specify a path and key or data-row ordinal. There are currently no reviewed source observations to count.

## Executable scope and dependencies

In a Python 3.12 virtual environment install requirements-qa.txt and run python scripts/run_recovered_qa.py. This stages the manifest-checking QA variant and the selected frozen CSVs. This run reproduced 28 passes and one precursor-closure warning in 29 checks (log 5). The recovered warning names four rows below 99 percent. Its wording about the worst row is unreliable. The cause requires the source values and denominator. No new scientific result follows from this rerun.

Logs 3 and 4 cover queue consistency and its 11 regression tests. After ORA-01 the eligible branches are source identification (02), code audit (07), mechanism literature (10) and integration (12). Audits 03–06 require 02. Analysis 08 requires all four and 07, then 09 tests robustness. Network assembly 11 requires 10. Synthesis 13 requires 09, 11 and 12. The outstanding reproducibility checklist includes source access and rights, transcription and replicate checks, code and environment reconstruction, justified transformations, sensitivity and independently reviewed outputs. Only QA dependencies have been prepared here.
