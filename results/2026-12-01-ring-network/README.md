# From oleate in frying oils to a proposed APAA intermediate

![Classes of cyclic products and the proposed conversion to APAA-C18](ring-network.svg)

**Figure.** The solid arrows show the authors’ attribution of two classes of saturated C18 cyclic products to oleate in used sunflower oils. The observed quantities are endpoint composition after six hours of potato frying at fluctuating temperatures between 140 and 200 °C. Both oils already contained background cyclic material according to the authors. Each Table 1 column describes one fryer; eight peaks within a column are components of the same fraction. The dashed arrow shows the CL-72 proposal to test a purified cyclohexyl product. No conversion measurement, kinetic rate or absolute yield is encoded. Arrow choice does not distinguish between the competing radical and concerted mechanisms. [Source audit](../../docs/audits/ORA-10-mechanism-sources.md)

The new scoped figure uses the reviewed CSVs in `data/network/` and `data/literature/`. From the repository root, run the command below using Python 3.12, Graphviz dot 2.42.4 and DejaVu Sans. A writable font cache avoids environment-specific font warnings. DOT is the editable drawing source. SVG was generated without manual changes.

```sh
XDG_CACHE_HOME=/tmp/ora-font-cache python analysis/network/scoped.py --out /tmp/ora-ring-figure
```

## Mapping and exclusions

| Recovered location | Reviewed use |
| --- | --- |
| `recovered/network/compounds.csv#C003` and `compounds-1.csv#C003` | CMP-0001 retains the oleate acyl identity across unspecified carriers in mixed oils. The two compound snapshots contain 21 and 37 data rows. |
| `recovered/network/destaillats_integration_notes.md` line 20 | CMP-0002 and CMP-0003 group the five- and six-membered products. RXN-0001 and RXN-0002 retain the primary authors’ inference about precursor origin. OBS-0001–0016 were transcribed directly from REF-0002 p. 106 Table 1, peak and oil column as recorded in each row. The historical note has no matching numerical rows. |
| Same note, lines 24–26, CL-72 | CMP-0004 is the APAA-C18 assay target; RXN-0003 is the proposed conversion. The tested isomer, assay result and a source-specific detection limit are unavailable. |
| `recovered/network/reaction_evidence.csv#R020`, `reaction_evidence-1.csv#R020` and `reaction_evidence-2.csv#R020` | The three citations are versions of one entry in snapshots of 27, 53 and 57 rows. Review schemes give author interpretations of the primary assignments. The bare R020 reaction in each reactions snapshot has C001 and C014 as participants, so its identifier was not reused for the oleate edges. |
| `recovered/network/reactions.csv` and `reactions-1.csv` | Separate 20- and 32-row snapshots. Their other regimes, precursors and aromatic edges are outside the two-claim audit. The two nine-row isomer-assignment snapshots have no peak mapping to Dobson Table 1. |

The recovery manifest supplies the original file hashes. This bounded reconstruction does not recover a historical network release. Both candidate mechanisms use the same product identifications. The 16 observation rows preserve the printed percentages and number formatting; peak-specific stereochemistry remains unassigned wherever the table shows a dash. Reference 0001 remains in the shared bibliography as the source for the separate Bondetti analysis.
