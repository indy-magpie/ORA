# Separate review of the ORA-10 source checkpoint

A fresh reviewer inspected candidate `9f5a719` against base `5100e5663244e0c85d7e9d115750d89f07045693` and requested the original workbook cell locators for two corrected bibliographic fields. The reviewer rechecked candidate `8f0718a2dc8948b7ee8ce8823e613b6178ea7060` after the audit and reference notes were amended. Verdict on 1 December 2026: the corrected partial checkpoint passes review. Scientific acceptance remains blocked.

- C1. The audit bounds two claims and explains their selection. The reviewer independently parsed Corpus!J45 and H59 and the historical verification labels, checked both corrected values against Crossref, verified the review's reference to Dobson and identified the separate CLA paper.
- C2. The reviewer reconstructed the four-sentence indexed abstract and inspected the Dobson title. These support the stated scope. Heating conditions, assignments of the individual isomers and the review's oleic-acid scheme still require the indicated pages.
- C3. The reviewer verified the R020 rows in all three snapshots, the alternatives in Corpus!R59 and the experiment proposal at lines 24–26 of the integration note. The checked audit keeps product identification, author mechanisms and the project's APAA hypothesis distinct.

The reviewer ran `python scripts/verify_recovery.py`, `python scripts/check_workflow.py check`, `git diff 9f5a719..8f0718a`, `git diff --check 5100e56..8f0718a` and `git diff --check` successfully. Read-only Python checks matched all eight stored responses to the lookup log. The reviewer also checked the historical DOI's HTTP 404 independently and ran sha256sum on the audit, claims, references and attempt logs. Reviewed file hashes follow.

| File | SHA-256 |
| --- | --- |
| docs/audits/ORA-10-mechanism-sources.md | 4577a70800fa3edbe67630203f11dbd9fa21da74e59630e76da923ee4423f6e1 |
| data/audit/ORA-10-claims.csv | 37f7f452cf3c4b2e178846f3b7152e23ad8ff048f654fad460f34c1d0cff318d |
| data/literature/references.csv | da7922193c200b67baec59753bd25b50f1fd1fac896e40e6c7e0c0e759c2e3f0 |
| workflow/logs/ORA-10-attempt-2-sources.txt | 26660bf9369e1896417a7db60b21af3217f6641a25d48cd3644a3857a8c06b68 |
