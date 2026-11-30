ORA-02 · attempt 2 · fresh_context · pass
Base b2a4c54af10c55b257d889f859b02bac69f51d3b
Candidate b90489dc738f10aeba3f024daec0f8b6f34c21db
1380c0386af200f3e4e4b358b7d871492dbcb5382d26a52a87e86b36a516fc3e  docs/audits/ORA-02-sources.md
7733ac4146da1cca169f5641c6ed7faee16aced0cf1ff6d479cae08fc34d32ce  data/raw/source_manifest.csv
ab5070d905705cfb0930f7b3aba4a27fce6f72407d1c12acdd8de216076dc2d4  data/literature/references.csv
df739f2ca24d15547f2591729fc1ac3a1935e42a9d55a4650e416d8f0588f322  workflow/logs/ORA-02-attempt-2-1.txt
fd589d0e54ed695fe1f6c01f697cd9bb3a2ce2b00ad9e4a162ab914727821730  workflow/logs/ORA-02-attempt-2-2.txt
7cbd92be5797aa7e09a0bad58940539928bdbc50166b8f05b3f19dc62351e874  workflow/logs/ORA-02-attempt-2-3.txt

## ORA-02-C1
Pass. The separate reviewer inspected JATS and DOCX XML. Both media links identify the same DOCX. Table 1, the 18 S1A rows, S1B, the 32 before-burial and 19 after-burial S2 rows, S3's 39 product rows and S4's correlations confirm the five source links for four inputs. A–I headers identify the long-profile route.

## ORA-02-C2
Pass. The reviewer verified authors, DOI, PMID, PMCID, volume, issue and page range against the JATS and queried the Crossref API to verify print date, pagination and version-of-record licence. Hashes and retrieval dates agree with the manifest.

## ORA-02-C3
Pass. The XML specifies CC BY-NC 4.0 for the article. Separate supplement rights remain unresolved. No source binaries appear in the candidate diff. Denominators, independent preparations and individual transcriptions remain for later cards.

The reviewer ran python scripts/verify_recovery.py (38 files), python scripts/check_workflow.py check (13 records), sha256sum on source files and deliverables, unzip -tq on the DOCX, git diff across both candidate commits and Python XML, ZIP, CSV and Crossref checks. All exited zero.
