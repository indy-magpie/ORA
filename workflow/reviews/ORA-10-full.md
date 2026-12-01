# ORA-10 direct-source review

A fresh reviewer read the PDFs and the historical records independently. Initial candidate a8ff7ec required three corrections covering starting-oil background on p. 108, the continuing workup on p. 103 and the distinction between the printed reference and its DOI in Crossref. The reviewer checked the repairs in bd345bbdfeaa74467a938b91035af61fd187719f and returned **pass** for all criteria.

- C1. Both claims and their selection are explicit. Workbook DOI and issue conflicts are traced to cells, Crossref records and printed ref. 11.
- C2. The reviewer visually inspected Table 1 p. 106 and Figs. 3A and 4 pp. 768–769, read the experimental and discussion pages, compared all eight peak assignments and verified the temperature conflict and CL-72 locator.
- C3. The audit bounds endpoint composition by starting-oil background, distinguishes precursor inference from molecular observation, and identifies two proposed mechanisms and the untested APAA step.

The reviewer ran pdftotext, pdftoppm, pdfinfo, sha256sum, read-only CSV/workbook/metadata checks, git diff and git diff --check, python scripts/verify_recovery.py and python scripts/check_workflow.py check. All final checks passed. Final SHA-256 for the audit, claim table and reference table respectively were 6e7c9106f89b74e10eb0b31b0c01d0c97327044582fc63341b9e573b09bb3892, f7e4ca84b50e6ca6c9ac875b14fe0f1cdeab04a80d4604ea6df3323693b70290 and be2350b25d24c6717444d8b177452f9878c98d84348734b518ce6fbac658bc24.
