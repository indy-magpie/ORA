# Oleic-acid ring products and the proposed APAA intermediate

The two claims in `data/audit/ORA-10-claims.csv` ask which rings Dobson and colleagues identified and whether the papers connect those products experimentally to aromatic APAAs. The distinction determines which steps the project can include in its reaction network.

## Products identified in the used frying oils

Dobson et al. (1996), p. 102 §2.1, describe separate commercial fryers with one litre each of normal or high-oleate sunflower oil. Thirty 100 g potato batches per oil were fried for six minutes each at six-minute intervals over six hours, without replenishment. Temperature fluctuated between 140 and 200 °C. The thirty batches shared the same oil in each fryer. Saponification of 150 g of each used oil, methylation, fractionation and derivative preparation followed frying (pp. 102–103, §§2.2–2.3). These workup reagents are distinct from the frying conditions.

GC of methyl esters and GC/MS of dimethyloxazoline derivatives resolved eight components representing four basic C18 saturated monocyclic structures. Ring positions below use the original oleate chain numbering. The primary locators are Fig. 1 on p. 103, Figs. 2–3 on pp. 104–105, Table 1 on p. 106 and Fig. 4 on p. 107.

| Ring | Carbon positions | Table 1 peaks | Peak-specific configuration |
| --- | --- | --- | --- |
| Cyclopentyl | C5–C9 | 1, 4 | Unassigned individually |
| Cyclopentyl | C10–C14 | 2, 6 | 2 trans, 6 cis |
| Cyclohexyl | C4–C9 | 3, 5 | Unassigned individually |
| Cyclohexyl | C10–C15 | 7, 8 | 7 trans, 8 cis |

The authors assign oleate as precursor by structural analogy and the greater proportion of these compounds among cyclic products in high-oleate oil (discussion pp. 105, 107). The fryers contained mixed oils. On p. 108 the authors describe unpublished observations of baseline cyclic fatty acids in the starting oils, which they ascribe tentatively to deodorisation. Their endpoint measurements cannot allocate an amount of any individual species to formation during frying. The study supplies neither a pure-oleate tracer experiment nor a direct observation of a reactive intermediate. The authors considered a possible contribution from frying potatoes and cited unpublished observations in heated oil alone (p. 107).

## What the reaction schemes propose

Dobson et al., pp. 108–109, Fig. 5 and Table 2, propose allylic radicals and hydrogen shifts. They mark four of eight predicted five- or six-membered ring positions as unobserved in this study. Destaillats and Angers (2005), pp. 768–769 §2.1, Fig. 3A and Fig. 4, reuse Dobson’s structures and propose concerted cyclisation assisted by [1,6]-prototropic migration for cyclopentyl products 2 and 3 and [1,7] for cyclohexyl products 4 and 5. These are alternative author interpretations of the same structural evidence.

The review describes heating high-oleic sunflower oil at 275 °C while citing Dobson as ref. 11. Dobson p. 108 attributes 275 °C under nitrogen and 200 °C under air to an earlier study, ref. 2. For the Table 1 products, use the measured frying conditions in §2.1. Four constitutional structures and eight chromatographic components describe different levels of identification. Neither paper assays conversion of a purified cyclohexyl product into APAA-C18. CL-72 (integration note lines 24–26) proposes exactly that experiment. An aromatic intermediate or a negative APAA result cannot be inferred from these data.

## Conflicting project records

`recovered/network/reaction_evidence.csv`, `reaction_evidence-1.csv` and `reaction_evidence-2.csv` (all under `recovered/network/`) contain 27, 53 and 57 data rows, respectively. Each R020/S-DestaillatsAngers2005 row gives “not extracted” for the experiment and calls the study provisional and unread. The integration note, lines 5–10, records reading the review and attributes the structures to earlier experiments. The snapshots retain their separate identities. Repetition adds no independent experiment.

The recovered literature workbook, `recovered/literature/APAA_reference_corpus.xlsx`, contains two discrepancies corrected in the reference table on 1 December 2026. On the `Corpus` sheet, J45 gives Dobson's DOI as `10.1016/0009-3084(96)02576-6`, with K45 marked “Verified”. That DOI returned HTTP 404 from Crossref. Matching authors, title, year, volume and pages identified the DOI ending `02567-4`; the review cites the article on p. 772, ref. 11, and its publisher-deposited Crossref reference gives that DOI. For the review, H59 gives issue 11 and K59 reads “Verified”. The Crossref record for the DOI in J59 gives issue 10. R59 lists concerted, allylic-radical and alkali-isomerisation routes as unresolved alternatives. These are historical interpretations whose experimental conditions require separate checking.

## Source access

The author supplied both complete articles on 1 December 2026. File paths are in `data/literature/references.csv`; SHA-256 and page counts are in `workflow/logs/ORA-10-full-1.txt`. Restore the supplied PDFs to the indicated private paths to repeat the page checks. The earlier lookup log and blocked reports record the preceding metadata-only checkpoints.
