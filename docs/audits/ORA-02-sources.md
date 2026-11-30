# Bondetti source access checkpoint

On 30 November 2026 the recovered APAA_reference_corpus.xlsx, sheet1.xml row 32, supplied a candidate citation for Bondetti and colleagues, Archaeometry 63(3), 594–608, DOI 10.1111/arcm.12631. The workbook's verification and licensing labels have no independent authority. No publication or supplement was present in the research checkout or shared downloads. Crossref metadata, the Wiley article and Europe PMC lookup all returned HTTP 403. See workflow/logs/ORA-02-*.txt. No primary file, digest, authoritative bibliographic record or verified redistribution licence was obtained. No REF was promoted.

The source manifest records leads from the frozen CSVs and recovered README. The laboratory and field identifiers in the long table need to be joined to the corresponding source rows. The older unsuffixed treatments table additionally cites Table 1 and prose. Check the article, captions and all supporting files to resolve those differences and identify the actual supplement inventory before auditing values.

## Attempt 2 — primary files accessed on 30 November 2026

Crossref and the Europe PMC article front matter agree on the bibliographic identity of REF-0001 and DOI 10.1111/arcm.12631. The article XML identifies PMID 34219747 and PMCID PMC8247306. The publisher registered the article with Crossref. Europe PMC served the article JATS XML and a supplementaryFiles ZIP. The two supplementary-material links in the XML point to the same DOCX. Unzip ARCM-63-594-s001.docx from that ZIP. Retain the XML and DOCX in work/primary/PMC8247306/ for local checking. The manifest hashes the extracted DOCX because a newly generated ZIP may have different packaging.

The article licence paragraph and Crossref version-of-record licence specify CC BY-NC 4.0. The historical README's “CC-BY” omits the non-commercial restriction. The article describes the supporting material as author supplied. Separate reuse terms for the DOCX were not established here. Keep the primary files outside tracked outputs and use the retrieval URLs in the manifest.

### Routes from project records to reported tables

The manifest gives one row per source/input pairing. All recovered_input filenames are under recovered/bondetti/. locator refers to the named table or section in source_file. source_url returns XML or the ZIP containing the named member. sha256 is for the named source file, and retrieved_on is the UTC access date.

* Treatments: main Table 1 (arcm12631-tbl-0001) summarises laboratory conditions. S1A gives product, time, temperature, sealed status, powder and product amounts, detection and A–I columns, with a separate detection column for the no-powder arm. Eighteen printed data rows can supply paired conditions in 36 recovered records. S1B begins after the B heading with Red Deer1 and continues through Acorn seed in the next Word table. Check arm expansion and row identities in ORA-04.
* Field samples: S2 gives sample IDs and before-burial and six-month after-burial blocks. Read its caption for skimmed fats and its closing note on unquantifiable distributions. Preserve “?” and “-” separately during transcription review.
* Long isomers: the percentages belong to the A–I columns of S1A, S1B and S2. Laboratory treatment IDs are project identifiers. Resolve through treatment conditions, arm and source row, and field records through sample ID and burial block. A long row reuses the corresponding wide measurement. Confirmation of all 657 cells is ORA-05.
* Precursors: S3 is the table of initial product C18:1, C18:2 and C18:3 percentages with decimal commas. S4 contains correlation summaries. The distinction matters when checking the four non-closing precursor rows.

This inventory verifies source identity and coverage. Remaining questions include the precursor denominator, preparation independence, missing-value interpretation and faithful cell transcription.
