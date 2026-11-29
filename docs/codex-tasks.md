# ORA research task cards

These are future jobs, not findings. The queue and acceptance records live in
`workflow/tasks.json`. Read `docs/codex-loop.md` for the cycle and failure rules.
The first empirical milestone ends at ORA-09; the mechanism and integration
tracks supply the subsequent paper package. Work may continue on independent
eligible tasks if a required source blocks another track.

## ORA-01 — Confirm the baseline and provenance rules

Dependencies: none. Validation: repository.

Inputs: `README.md`; `docs/recovery.md`; `docs/provenance.md`; `docs/reproducibility.md`; `docs/recovery_manifest.csv`.

Record the actual repository baseline, recovered variants, supported QA commands and remaining gaps. Verify that the five current tables have the expected headers; inspect any rows already present rather than assuming they are still empty.

Deliverables: docs/audits/ORA-01-baseline.md and actual verification logs.

Acceptance criteria:

- **ORA-01-C1:** The 38-file recovery check passes; the protected archive and original manifests match the scaffold baseline.
- **ORA-01-C2:** The audit distinguishes recovered artifacts, source-checked evidence, historical interpretations and new results, with paths and commit references.
- **ORA-01-C3:** The provenance rules, task dependencies and reproducibility gaps are checked against the repository; no scientific acceptance is inferred from QA.

For large tables, checkpoint the covered row ranges and remaining rows. A
budget pause does not turn partial coverage into acceptance. Record the real
checks and evidence in the report; do not fabricate a successful run or review.

## ORA-02 — Establish the Bondetti primary-source inputs

Dependencies: ORA-01. Validation: source.

Inputs: `recovered/bondetti/README-2.md`; `recovered/bondetti/MANIFEST.v1.0.txt`; `recovered/literature/APAA_reference_corpus.xlsx`; `data/literature/references.csv`.

Resolve the exact publication and supplements from the recovered leads; verify bibliographic identity at the publisher or authoritative repository. Inventory which source supplies each of the four frozen CSVs. Read the required source material. Record access dates, rights, checksums for obtained files, and exact table/sheet/page locations. Use legitimately accessible copies; retain a retrieval recipe where redistribution is not permitted.

Deliverables: docs/audits/ORA-02-sources.md, data/raw/source_manifest.csv with documented columns, and verified REF rows.

Acceptance criteria:

- **ORA-02-C1:** The exact paper and every supplement needed for the four dataset audits are identified, accessed and mapped to the corresponding recovered input; an unavailable required input blocks dependent audits.
- **ORA-02-C2:** Bibliographic details, access basis, source locators, retrieval dates and file hashes or an explicit no-local-file reason are recorded.
- **ORA-02-C3:** References are verified rather than copied from placeholder workbook entries; source redistribution terms and unresolved ambiguities are explicit.

For large tables, checkpoint the covered row ranges and remaining rows. A
budget pause does not turn partial coverage into acceptance. Record the real
checks and evidence in the report; do not fabricate a successful run or review.

## ORA-03 — Audit precursor compositions

Dependencies: ORA-02. Validation: source.

Inputs: `recovered/bondetti/bondetti2021_precursor_ufa.csv`; `results/2026-10-24-recovery-qa/00_qa_report.csv`; `data/raw/source_manifest.csv`.

Check all 39 recovered precursor rows against the mapped primary material, retaining original representations. Investigate the four closure warnings and the historical warning-label defect separately. Determine whether non-closure reflects transcription, rounding, omitted components or an unresolved cause; do not force sums to 100.

Deliverables: docs/audits/ORA-03-precursors.md, a cell-level audit table under data/audit/, and source-checked observations or reviewed input rows where justified.

Acceptance criteria:

- **ORA-03-C1:** Every precursor row and quantitative field has a source locator and an explicit match, discrepancy or unresolved assessment.
- **ORA-03-C2:** Each closure warning has a source-backed explanation or a visible unresolved status; corrections never overwrite recovered values.
- **ORA-03-C3:** Units, denominators, component coverage and missingness are documented; any unresolved value has an explicit consequence for analysis eligibility.

For large tables, checkpoint the covered row ranges and remaining rows. A
budget pause does not turn partial coverage into acceptance. Record the real
checks and evidence in the report; do not fabricate a successful run or review.

## ORA-04 — Audit treatment conditions and outputs

Dependencies: ORA-02. Validation: source.

Inputs: `recovered/bondetti/bondetti2021_treatments-1.csv`; `recovered/bondetti/bondetti2021_treatments.csv`; `recovered/bondetti/bondetti2021_treatments(1).csv`; `data/raw/source_manifest.csv`.

Audit the 75-row hash-matched treatments file. Compare alternative files only to explain their relationship. Check feedstock, temperature, duration, atmosphere, matrix/catalyst, workup and measured products. Identify experimental units and repeated measurements.

Deliverables: docs/audits/ORA-04-treatments.md and a row/cell audit table with source mappings.

Acceptance criteria:

- **ORA-04-C1:** The selected freeze file is identified by hash; every included treatment and quantitative value is checked against a source locator.
- **ORA-04-C2:** Condition fields, units and experimental/technical replicate relationships are preserved; missing or unreported conditions are explicit.
- **ORA-04-C3:** Alternative-file differences and all corrections/exclusions are recorded without silently merging snapshots or treating relative abundances as yields.

For large tables, checkpoint the covered row ranges and remaining rows. A
budget pause does not turn partial coverage into acceptance. Record the real
checks and evidence in the report; do not fabricate a successful run or review.

## ORA-05 — Audit isomer profiles and assignments

Dependencies: ORA-02. Validation: source.

Inputs: `recovered/bondetti/bondetti2021_isomers_long.csv`; `recovered/network/isomer_assignments.csv`; `recovered/network/isomer_assignments-1.csv`; `data/raw/source_manifest.csv`.

Audit the 657-row long table in checkpointed batches. Verify how values were extracted, normalised and keyed to samples. Treat network assignment files as unverified leads. Keep paper-specific isomer labels and identification uncertainty.

Deliverables: docs/audits/ORA-05-isomers.md, complete extraction/row audit, and an explicit assignment crosswalk if source-supported.

Acceptance criteria:

- **ORA-05-C1:** All long-table rows have a traceable source/extraction route and value assessment; digitisation uncertainty is recorded where applicable.
- **ORA-05-C2:** Duplicate keys, joins, normalisation denominators, zero/non-detection distinctions and sample independence are examined.
- **ORA-05-C3:** Isomer equivalences are established from source evidence or remain unresolved; matching letters alone never justify a structural assignment.

For large tables, checkpoint the covered row ranges and remaining rows. A
budget pause does not turn partial coverage into acceptance. Record the real
checks and evidence in the report; do not fabricate a successful run or review.

## ORA-06 — Audit archaeological and other field samples

Dependencies: ORA-02. Validation: source.

Inputs: `recovered/bondetti/bondetti2021_field_samples.csv`; `data/raw/source_manifest.csv`.

Check the 51 recovered records and their sample contexts. Distinguish source-reported interpretation from observed chemical measurements, and establish which rows are independent samples. Record limits on comparing field material with laboratory treatments.

Deliverables: docs/audits/ORA-06-field-samples.md and a source-linked row audit.

Acceptance criteria:

- **ORA-06-C1:** All records and measured values are linked to primary locations, with discrepancies and unknown context retained.
- **ORA-06-C2:** Sample identities, dependence, detection limits where reported, and laboratory/field distinctions are explicit.
- **ORA-06-C3:** Any biological-source or archaeological attribution is labelled as observation, source-author interpretation or project inference with its evidential basis.

For large tables, checkpoint the covered row ranges and remaining rows. A
budget pause does not turn partial coverage into acceptance. Record the real
checks and evidence in the report; do not fabricate a successful run or review.

## ORA-07 — Review recovered analysis code

Dependencies: ORA-01. Validation: repository.

Inputs: `analysis/README.md`; `recovered/bondetti/README-2.md`; `recovered/bondetti/apaa_common.py`; `recovered/bondetti/00_data_QA-1.py`; `recovered/bondetti/03_linear_mixture_null.py`; `recovered/bondetti/03_linear_mixture_null-2.py`.

Inspect all recovered scripts 00–06 and their input/output dependencies. Review compositional calculations, mixture constraints, optimisation, fitting/evaluation separation, parameter selection, zero handling and identifiability. Compare both script-03 variants before choosing a reviewed implementation. Define the intended analyses and sensitivity checks before looking for a preferred conclusion.

Deliverables: docs/audits/ORA-07-code-review.md and analysis/plan.md with dependency graph, variant decision and proposed checks.

Acceptance criteria:

- **ORA-07-C1:** Every recovered analysis script and downstream dependency is accounted for, including historical absolute-path fallbacks and prior-output dependencies.
- **ORA-07-C2:** The two mixture implementations are compared and the selection is justified by methods and research questions rather than favourable results.
- **ORA-07-C3:** Required corrections, statistical assumptions, meaningful tests, dependencies and a reproducible run order are documented; no historical execution is invented.

For large tables, checkpoint the covered row ranges and remaining rows. A
budget pause does not turn partial coverage into acceptance. Record the real
checks and evidence in the report; do not fabricate a successful run or review.

## ORA-08 — Implement and reproduce the reviewed analysis

Dependencies: ORA-03, ORA-04, ORA-05, ORA-06, ORA-07. Validation: analysis.

Inputs: `analysis/plan.md`; `docs/audits/ORA-03-precursors.md`; `docs/audits/ORA-04-treatments.md`; `docs/audits/ORA-05-isomers.md`; `docs/audits/ORA-06-field-samples.md`.

Port only the reviewed implementation into analysis/, keeping the archive unchanged. Build declared inputs from audited values with a change log and explicit inclusion rules. Establish and actually test the software environment. Run from a clean checkout/worktree without old outputs. An unresolved datum may be excluded only with a documented scientific reason and sensitivity implications; unresolved essential inputs block the run.

Deliverables: Reviewed code, tested environment/lock information, transformation records and a versioned results/<date>-bondetti-reviewed/ package.

Acceptance criteria:

- **ORA-08-C1:** The implementation and each transformation are traceable to archived code or documented new work; inputs, exclusions, units and keys are explicit.
- **ORA-08-C2:** A clean rerun using declared dependencies and inputs succeeds, with real logs, parameters/seeds, input/output hashes and a recorded source commit.
- **ORA-08-C3:** Numerical outputs pass justified checks or source comparisons with declared tolerances; reproduced old numbers are distinguished from newly computed and scientifically validated results.

For large tables, checkpoint the covered row ranges and remaining rows. A
budget pause does not turn partial coverage into acceptance. Record the real
checks and evidence in the report; do not fabricate a successful run or review.

## ORA-09 — Assess robustness and produce the first result package

Dependencies: ORA-08. Validation: analysis.

Inputs: `analysis/plan.md`; `the accepted ORA-08 result package`.

Execute the prespecified, scientifically relevant sensitivity checks. Examine alternative zero handling, normalisation, exclusions, small-sample dependence and model assumptions where applicable. Test any claimed interpretive threshold only after verifying its source and derivation. Do not search thresholds to maximise agreement with a desired story.

Deliverables: A versioned robustness run, a generated figure with data/script/caption, and docs/findings-bondetti.md.

Acceptance criteria:

- **ORA-09-C1:** Relevant sensitivity choices and uncertainty are justified in advance or clearly labelled exploratory; independent observations are counted correctly.
- **ORA-09-C2:** A clean command regenerates the figure from the accepted results and records units, denominators and uncertainty or its absence.
- **ORA-09-C3:** The memo separates robust observations, method-dependent results and unsupported inferences, including limits on absolute yield and archaeological source attribution.

For large tables, checkpoint the covered row ranges and remaining rows. A
budget pause does not turn partial coverage into acceptance. Record the real
checks and evidence in the report; do not fabricate a successful run or review.

## ORA-10 — Verify the load-bearing mechanism literature

Dependencies: ORA-01. Validation: source.

Inputs: `recovered/network/README-4.md`; `recovered/network/destaillats_integration_notes.md`; `recovered/network/reaction_evidence.csv`; `recovered/network/reaction_evidence-1.csv`; `recovered/network/reaction_evidence-2.csv`; `recovered/literature/APAA_reference_corpus.xlsx`.

Inventory competing versions without declaring one canonical. Select and list a bounded first set of up to ten load-bearing claims about precursor range, ring formation or aromatisation. Verify citations and read the primary experimental passages where available. Separate reaction conditions, product identification, isolated intermediates and proposed mechanisms. Preserve conflicting notes and negative evidence.

Deliverables: docs/audits/ORA-10-mechanism-sources.md, verified references and a source/claim audit table.

Acceptance criteria:

- **ORA-10-C1:** The selected claim set and its selection rationale are explicit; bibliographic placeholders are resolved or remain visibly unverified.
- **ORA-10-C2:** Each claim is checked at an exact primary location or labelled secondary/unavailable; inaccessible decisive material is recorded as a blocker for accepting that claim.
- **ORA-10-C3:** Observed products, intermediate evidence, author mechanisms and project hypotheses remain distinct, including contrary evidence and condition-specific limits.

For large tables, checkpoint the covered row ranges and remaining rows. A
budget pause does not turn partial coverage into acceptance. Record the real
checks and evidence in the report; do not fabricate a successful run or review.

## ORA-11 — Assemble a reviewed, bounded reaction network

Dependencies: ORA-10. Validation: source.

Inputs: `docs/audits/ORA-10-mechanism-sources.md`; `recovered/network/`; `docs/provenance.md`; `data/network/`; `data/literature/`.

Reconcile only the records needed for the audited claim set. Build a new explicitly scoped reviewed network with legacy-path/key mappings. Do not manufacture the historical v0.3 or combine suffix-latest files into a supposed release. Add a small provenance-table validator if it is needed for repeatable ID/foreign-key/controlled-value checks; label it new code.

Deliverables: Reviewed CSV tables, a version mapping/audit, a reproducible scoped network figure and meaningful table-validation results.

Acceptance criteria:

- **ORA-11-C1:** Every CMP/RXN/OBS/EVD/REF link and controlled value is checked; reported-observation evidence has an observation and exact source locator.
- **ORA-11-C2:** Each edge states evidential status and conditions; unsupported edges are excluded or explicitly labelled hypotheses, and unresolved identities stay unresolved.
- **ORA-11-C3:** Legacy provenance, version boundaries, diagram generation and scope omissions are documented; graph connectivity is never presented as proof of a mechanism.

For large tables, checkpoint the covered row ranges and remaining rows. A
budget pause does not turn partial coverage into acceptance. Record the real
checks and evidence in the report; do not fabricate a successful run or review.

## ORA-12 — Reconcile the incomplete experimental integration

Dependencies: ORA-01. Validation: source.

Inputs: `docs/freeze_comparison.csv`; `recovered/integration/MANIFEST.txt`; `recovered/integration/claims.csv`; `recovered/integration/materials.csv`; `recovered/integration/phd_material_experiments.csv`; `recovered/integration/phd_actualistic_experiments.csv`; `recovered/integration/09_experimental_bridge.py`.

Investigate the three mismatches and six missing freeze inputs using accessible files and the underlying thesis/source passages. Check the unresolved feedstock-charge quantity without silently correcting it. Keep laboratory and actualistic studies separate. This task may finish with a documented unrecoverable gap, but cannot accept the missing integration as reproduced.

Deliverables: docs/audits/ORA-12-integration.md, an updated comparison kept separately from the historical one, and supported source/claim mappings.

Acceptance criteria:

- **ORA-12-C1:** Each mismatch and missing artifact has a documented search/comparison outcome; any recovered file is separately inventoried and not silently substituted.
- **ORA-12-C2:** The feedstock-charge query and experimental conditions are checked at exact source locations or explicitly unresolved with consequences for use.
- **ORA-12-C3:** The bridge is either reproduced on fully declared supported inputs or excluded with a precise reason; newly written replacements are never called recovered historical builders.

For large tables, checkpoint the covered row ranges and remaining rows. A
budget pause does not turn partial coverage into acceptance. Record the real
checks and evidence in the report; do not fabricate a successful run or review.

## ORA-13 — Prepare a paper-ready research package

Dependencies: ORA-09, ORA-11, ORA-12. Validation: synthesis.

Inputs: `docs/findings-bondetti.md`; `the accepted ORA-09 and ORA-11 outputs`; `docs/audits/ORA-12-integration.md`; `docs/reproducibility.md`.

Prepare a concise findings/methods/limitations draft, one principal mechanism figure and a short claim/evidence table, with full records in supplementary material. Tie every empirical statement to an accepted source or result. Preserve unresolved disagreements. Audit reproducibility and data/software availability; identify author decisions on rights, licensing and final publication.

Deliverables: docs/paper/ draft materials, a results/figure index, completed or explicitly outstanding checklist entries, and a release-candidate inventory.

Acceptance criteria:

- **ORA-13-C1:** Every central claim maps to checked evidence/results, with contrary evidence, scope and uncertainty visible; missing work is not narrated as completed.
- **ORA-13-C2:** A fresh checkout regenerates the selected paper outputs using declared inputs, or each restricted-input exception has a precise retrieval route and limitation.
- **ORA-13-C3:** The package distinguishes a reviewed draft from author-approved publication; outstanding scientific, licensing and dissemination decisions are listed, with no automatic public release.

For large tables, checkpoint the covered row ranges and remaining rows. A
budget pause does not turn partial coverage into acceptance. Record the real
checks and evidence in the report; do not fabricate a successful run or review.
