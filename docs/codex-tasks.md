# ORA research task cards

These are future jobs, not findings. The queue and acceptance records live in
`workflow/tasks.json`. Read `docs/codex-loop.md` for the cycle and failure rules.
The first empirical milestone ends at ORA-09; the mechanism and integration
tracks supply the subsequent paper package. Work may continue on independent
eligible tasks if a required source blocks another track.

ORA-14 to ORA-20 were added on 1 December 2026, after the first paper package
was accepted. They extend the criterion, citing-literature and mechanism tracks
toward a revised package. ORA-17 and ORA-18 need author-supplied files under the
ignored `work/` directory; record filenames, SHA-256 digests and receipt dates,
and block the task if a required file is absent.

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

## ORA-14 — Audit the recovered network versions for internal consistency

Dependencies: ORA-11, ORA-12. Validation: repository.

Inputs: `recovered/network/`; `recovered/integration/claims.csv`; `recovered/integration/precursor_mechanism_matrix.csv`; `recovered/integration/precursor_mechanism_matrix-1.csv`; `docs/recovery.md`; `docs/audits/ORA-12-integration.md`; `any author-supplied audit notes under work/leads/`.

Check every recovered compound, reaction, evidence, isomer and matrix file, version by version, without choosing a canonical one or editing the archive. For each version test: identifier uniqueness and foreign keys; reactions without evidence and compounds without any reaction; proposed or inferred intermediates with no onward reaction; endpoint observations recorded as evidence for an unobserved intermediate step; edges, class labels or notes that still assert something the claims register marks withdrawn or corrected; source-access labels that disagree between files; the grade and strength vocabularies in use; side-chain index conventions that differ between sources; register claims whose status rests on single unreplicated samples; and claims that depend on an alignment the register itself marks unresolved. Treat supplied audit notes as leads to confirm or refute. Add a small checker if it makes the tests repeatable; label it new code.

Deliverables: docs/audits/ORA-14-network-consistency.md, a row-level table under data/audit/ keyed by file and original row key, and any new checker with its log.

Acceptance criteria:

- **ORA-14-C1:** Every recovered network and integration table version is covered by the declared checks; each finding cites the file path and original row key, and the protected archive is unchanged.
- **ORA-14-C2:** Each disagreement between the claims register and a table, and between versions of the same table, is listed with exact rows and left unrepaired; no version is declared canonical or merged.
- **ORA-14-C3:** Mechanical findings are separated from scientific judgements; each finding states its consequence for use in a reviewed network, and no legacy row is promoted to evidence by this audit.

For large tables, checkpoint the covered row ranges and remaining rows. A
budget pause does not turn partial coverage into acceptance. Record the real
checks and evidence in the report; do not fabricate a successful run or review.

## ORA-15 — Establish the C20/C18 criterion baseline and its margins

Dependencies: ORA-04, ORA-06, ORA-09. Validation: analysis.

Inputs: `data/raw/source_manifest.csv`; `data/audit/ORA-04-treatment-cells.csv`; `data/audit/ORA-06-field-cells.csv`; `results/2026-12-01-bondetti-reviewed/rapeseed.csv`; `results/2026-12-01-bondetti-reviewed/rapeseed_contrasts.csv`; `results/2026-12-01-bondetti-reviewed/reference_distances.csv`; `recovered/integration/claims.csv`.

Record how REF-0001 itself states the APAA C20/C18 criterion: which quantity is the numerator, the value and the qualifier attached to it, the reference groups and counts behind it, the burial test and its size, what the article says about C20 APAAs from non-aquatic sources, which temperatures and durations were tested for formation, and the limits the authors state. Enter these as source-checked rows, keeping reported observations apart from author interpretation and preserving the article's wording at the stated locator. Then, from audited cells only, tabulate the reported C20/C18 values by commodity group with counts, the lowest value in the aquatic group and the highest outside it, and their difference. Tabulate the profile distance between rapeseed treatments for all pairs, naming the conditions that differ, beside the distances between the pure-precursor references. Treat register claims CL-22 and CL-23 as leads to reproduce or correct. Do not fit, tune or propose a threshold.

Deliverables: Source-checked REF-0001 observation and evidence rows, a versioned results/<date>-criterion/ package with a clean regeneration command, and docs/findings-criterion.md.

Acceptance criteria:

- **ORA-15-C1:** Each recorded statement about the criterion has an exact locator, is typed as reported observation or author interpretation, and keeps the article's own qualifiers; nothing is restated more strongly or more weakly than printed.
- **ORA-15-C2:** Every derived value regenerates from audited cells by a clean command with counts, denominators, missingness and laboratory/field separation explicit; each legacy figure is reproduced or shown not to reproduce, with the reason.
- **ORA-15-C3:** The memo states what these data can and cannot support: no threshold is proposed or evaluated for classification accuracy, relative ratios are not treated as yields, and small group sizes are reported as counts and not as population estimates.

For large tables, checkpoint the covered row ranges and remaining rows. A
budget pause does not turn partial coverage into acceptance. Record the real
checks and evidence in the report; do not fabricate a successful run or review.

## ORA-16 — Map reported ring positions to APAA side-chain indices

Dependencies: ORA-05, ORA-11. Validation: analysis.

Inputs: `data/literature/observations.csv`; `data/literature/evidence.csv`; `data/network/compounds.csv`; `data/audit/ORA-05-assignment-crosswalk.csv`; `docs/audits/ORA-10-mechanism-sources.md`; `recovered/network/isomer_assignments.csv`; `recovered/network/isomer_assignments-1.csv`; `results/2026-12-01-bondetti-reviewed/reference.csv`.

For every ring position in the reviewed records, both those identified and those a source scheme predicts without observing, compute the alkyl and carboxyl-side chain lengths that an ortho-disubstituted benzene ring at the same carbons would carry, using the chain-length identity: ring start minus one, plus ring size, plus alkyl length, equals parent chain length. State the index convention used and reconcile it with any source that counts differently. Test the calculation on the two cases the recovered isomer tables call mechanistically anchored. Then set the resulting indices beside the isomer ranges the sources report for oleate-derived APAAs and beside the oleate reference profile, as a conditional comparison only: the REF-0001 peak letters remain unresolved across studies under ORA-05. Create no structural assignment.

Deliverables: New code under analysis/network/, a versioned results/<date>-ring-positions/ table and README, and docs/audits/ORA-16-ring-positions.md.

Acceptance criteria:

- **ORA-16-C1:** Each ring position has a source locator and a status of identified, predicted but unobserved, or project hypothesis; the arithmetic, index convention and test cases are explicit.
- **ORA-16-C2:** The table regenerates from tracked inputs by a clean command; every comparison with an APAA profile is labelled conditional on the unresolved letter alignment and on the sources' identification limits.
- **ORA-16-C3:** The note states that positional correspondence is not evidence of conversion, that a missing isomer is not a negative result without a detection limit, and that the purified-intermediate experiment remains a proposal.

For large tables, checkpoint the covered row ranges and remaining rows. A
budget pause does not turn partial coverage into acceptance. Record the real
checks and evidence in the report; do not fabricate a successful run or review.

## ORA-17 — Audit how the citing literature states and applies the criterion

Dependencies: ORA-15. Validation: source.

Inputs: `docs/findings-criterion.md`; `docs/provenance.md`; `data/literature/references.csv`; `author-supplied citation-database exports and lead files under work/leads/`; `author-supplied full texts and supplements under work/primary/ORA-17/`.

First extend docs/provenance.md with a citing-statement table (`citations.csv`, `CIT-0001` upward): one row per statement in a citing work about the criterion or about APAA formation conditions, with the citing and cited references, exact locator, the criterion as printed (numerator, operator and value), which of the cited article's qualifiers are carried, the wording on formation conditions, whether the statement is applied to samples and to how many, whether published per-sample values allow the classification to be recomputed, access basis and review status. Enumerate the works citing REF-0001 from at least two citation sources, deduplicated by DOI, with counts per source and access status per work. Read each accessible work directly and record its statements. Supplied lead files and their classifications are unverified: confirm, correct or leave each unverified. Where a printed form of the criterion differs from REF-0001, record exactly what is printed and test against published per-sample data whether classification followed the printed form; where those data are unavailable, record that the effect cannot be determined. Quote only the few words needed to fix a reading. Record works from one research group, or reusing one dataset, as dependent.

Deliverables: The schema extension, data/literature/citations.csv, verified reference rows, a coverage table and docs/audits/ORA-17-citing-literature.md.

Acceptance criteria:

- **ORA-17-C1:** The citing population is enumerated from at least two sources with counts, deduplication and per-work access status; coverage limits and any concentration by research group or access route are stated; works not read are labelled and not classified.
- **ORA-17-C2:** Every recorded statement is checked at an exact locator in the document actually read, by direct reading and not from an automated summary; each lead classification is confirmed, corrected or left unverified with the reason.
- **ORA-17-C3:** The audit separates what is printed, how it is applied and whether the published data show an effect on classification; it attributes no cause or intent to any discrepancy and describes each work only as far as the checked rows support.

For large tables, checkpoint the covered row ranges and remaining rows. A
budget pause does not turn partial coverage into acceptance. Record the real
checks and evidence in the report; do not fabricate a successful run or review.

## ORA-18 — Source-check the historical mechanism claims

Dependencies: ORA-10, ORA-14. Validation: source.

Inputs: `docs/audits/ORA-10-mechanism-sources.md`; `docs/audits/ORA-14-network-consistency.md`; `recovered/network/README-4.md`; `recovered/network/reaction_evidence-2.csv`; `recovered/network/compounds-1.csv`; `recovered/network/reactions-1.csv`; `recovered/integration/precursor_mechanism_matrix-1.csv`; `recovered/integration/claims.csv`; `author-supplied full texts under work/primary/ORA-18/`.

Continue ORA-10 beyond its first two claims. Select and list up to ten further load-bearing claims with the reason for each, covering: which precursors cyclise under alkaline conditions and the negative controls; any catalyst-free thermal route and any intermediate isolated from it; where an aromatic product was observed in the heated mixture and where it appeared only after catalytic or other analytical treatment; the bicyclic branch and its share of products; proposed hydrogen-transfer steps and any search for their co-products; which source each arrow of the schemes used in archaeological papers cites, and what that source reports; and whether C20 or C22 precursors were heated under controlled conditions. For every yield and product identification record the conditions and the full measurement chain (preparation, catalyst, enrichment and derivatisation), and state whether the reported property, such as aromaticity or saturation, was present before that chain. For a source not in English give the original passage locator and identify the translation. A source not supplied leaves its claims visibly unverified.

Deliverables: docs/audits/ORA-18-mechanism-sources.md, a source and claim audit table under data/audit/, verified reference rows and source-checked observations.

Acceptance criteria:

- **ORA-18-C1:** The claim set and its rationale are explicit; each claim is checked at an exact primary location in a source actually read, or labelled secondary or unavailable; legacy access labels are not inherited.
- **ORA-18-C2:** Every observation records its conditions and measurement chain; a property created by workup or catalytic treatment is never recorded as a property of the heated product, and each yield keeps its denominator and product class.
- **ORA-18-C3:** Observed products, isolated intermediates, author mechanisms, later citations of them and project hypotheses remain distinct; contrary evidence and conflicts between sources and legacy notes are preserved; translations are identified.

For large tables, checkpoint the covered row ranges and remaining rows. A
budget pause does not turn partial coverage into acceptance. Record the real
checks and evidence in the report; do not fabricate a successful run or review.

## ORA-19 — Extend the reviewed network and generate the precursor-by-route matrix

Dependencies: ORA-14, ORA-16, ORA-18. Validation: source.

Inputs: `docs/audits/ORA-18-mechanism-sources.md`; `docs/audits/ORA-14-network-consistency.md`; `docs/audits/ORA-16-ring-positions.md`; `docs/provenance.md`; `data/network/`; `data/literature/`; `analysis/network/scoped.py`.

Add the audited ORA-18 claims to the reviewed tables. Extend docs/provenance.md so that ring formation and aromatisation are always separate reactions and each compound carries a controlled product class (acyclic precursor, non-aromatic monocyclic, bicyclic or aromatic); record the migration of the ORA-11 rows. Attach an endpoint observation to an overall-conversion reaction, never to an unobserved intermediate step. Generate, from the evidence rows and not by hand, a matrix of precursor against route with separate entries for ring formation and for aromatisation, each one of: demonstrated under stated conditions, proposed, contradicted, not tested, or carried by citation only. Include a precursor as an explicit not-tested row where the audited sources report no controlled experiment. Regenerate the principal figure with evidential status on every edge and with missing steps shown as gaps. Propose no replacement mechanism.

Deliverables: Reviewed CSV tables with legacy mappings, validator results, and a versioned results/<date>-network/ package holding the generated matrix and figure with data, script and caption.

Acceptance criteria:

- **ORA-19-C1:** Every CMP/RXN/OBS/EVD/REF link and controlled value validates; the schema changes and the migration of earlier reviewed rows are documented; legacy locators are retained.
- **ORA-19-C2:** The matrix and figure regenerate from tracked tables by a clean command; every cell traces to evidence rows or is explicitly not tested, and no cell or edge combines ring formation with aromatisation.
- **ORA-19-C3:** Each edge states its status and conditions; unsupported steps appear as hypotheses or gaps, connectivity is not presented as a route operating in a cooking vessel, and scope omissions are listed.

For large tables, checkpoint the covered row ranges and remaining rows. A
budget pause does not turn partial coverage into acceptance. Record the real
checks and evidence in the report; do not fabricate a successful run or review.

## ORA-20 — Revise the paper package

Dependencies: ORA-15, ORA-17, ORA-19. Validation: synthesis.

Inputs: `docs/paper/`; `docs/findings-bondetti.md`; `docs/findings-criterion.md`; `docs/audits/ORA-17-citing-literature.md`; `the accepted ORA-19 matrix and figure`; `docs/reproducibility.md`; `any author-supplied review notes under work/leads/`.

Revise the draft so that it carries four linked parts: the laboratory reanalysis, the criterion as its source states it, how the citing literature states and applies it, and the mechanism evidence summarised by the matrix and figure, with full records as supplementary material. Report the model comparison as the results support it, including its sensitivity to individual foods. State the conditions under which the pure-precursor references and the foods were heated. Attribute every published result to its source in the abstract and the text. Verify and cite existing guidance on these biomarkers and earlier archaeological use of the cyclic fatty acid literature before positioning the paper against them. Treat supplied review notes as leads. Replace internal project notes in the reference list with accepted records or supplementary material. Prepare, for author approval and without deciding them, the authorship and acknowledgement lines, a factual statement of the author's prior involvement in any reanalysed study drawn from that study's published acknowledgements, the data and code availability statement, and the reuse terms of each source whose data are extracted.

Deliverables: Revised docs/paper/ draft, claim and evidence table, supplementary index, regeneration script and an updated list of author decisions.

Acceptance criteria:

- **ORA-20-C1:** Every central claim maps to accepted evidence or results with scope, contrary evidence and uncertainty; statements about other authors' work go no further than the checked rows; missing work is not narrated as completed.
- **ORA-20-C2:** A fresh checkout regenerates the selected outputs from declared inputs, or each restricted input has a precise retrieval route and stated limitation.
- **ORA-20-C3:** The package distinguishes a reviewed draft from author-approved publication; authorship, the prior-involvement statement, venue, licences, reuse rights and inclusion of proposed experiments are listed as open author decisions, with no public release.

For large tables, checkpoint the covered row ranges and remaining rows. A
budget pause does not turn partial coverage into acceptance. Record the real
checks and evidence in the report; do not fabricate a successful run or review.
