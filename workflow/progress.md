# Research checkpoint

2 December 2026. ORA-14, ORA-15 and ORA-16 passed separate review and reached this invocation’s three-completion limit. ORA-17 and ORA-18 have input-only blocked reports. ORA-19 depends on ORA-18; ORA-20 depends on ORA-17 and ORA-19. No further task is currently eligible.

**ORA-17.** Place forward-citation exports for Bondetti et al. (10.1111/arcm.12631) from at least two named citation sources in work/leads/, ideally including retrieval dates, identifiers and full bibliographic fields. Supply accessible citing papers and their per-sample supplements or documented access gaps in work/primary/ORA-17/. Enumerate and deduplicate the exports; document the citing-statement schema in docs/provenance.md before entering any rows.

**ORA-18.** Place lawfully obtained primary pages in work/primary/ORA-18/ covering the experimental conditions, product identification, workup and yield denominators. Start with Michael (1966, parts II–III) for the heated versus Pd/C-treated fractions and Sagredos (1971) for the diene controls. Provide original pages plus any translation used for non-English passages. Check supplied claims and explicitly mark the remainder unavailable.

No citing-statement or product-class rows were entered. The two authorised schema changes must be recorded in docs/provenance.md before the respective data are added. Patch commit e3698a1 was limited to the three requested files. The same four workflow test cases failed at the baseline and immediately after the patch; see workflow/logs/ORA-14-queue-tests.txt.
