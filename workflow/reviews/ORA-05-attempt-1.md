ORA-05 · attempt 1 · fresh_context · pass
Base d3c5100f93eeb0bbfa436658e2c698571071469b; candidate 44512ecb206b3dcc11ee5a530b6f3d09bba9db79
761bedb9071870beb9755174b301a385d0729b1ac1b324db299b1eb7d178b3b6  analysis/audits/isomer_cells.py
c765ad89a6194c47c455301949fd4fa7e6a807015c9bfaf255fd2c73aafdf070  data/audit/ORA-05-assignment-crosswalk.csv
c95159e8f045484545b9137728023007291907d7153d6c94e2d3804d02efbaf0  data/audit/ORA-05-isomer-cells.csv
0176fdc9dafce89c8741309f1c2c41d617664af3ff017c4d3ec962012545475a  docs/audits/ORA-05-isomers.md
8937da29be1a423a6718460a18608e8e01a188ea2a9a896330e0bf5625d4e72a  workflow/logs/ORA-05-1.txt
209f6ccc0d2f8dc45508acf592ce144867e4c5518a62e8ab3d9b0f23c0596c59  workflow/logs/ORA-05-2.txt
df739f2ca24d15547f2591729fc1ac3a1935e42a9d55a4650e416d8f0588f322  workflow/logs/ORA-05-3.txt
fd589d0e54ed695fe1f6c01f697cd9bb3a2ce2b00ad9e4a162ab914727821730  workflow/logs/ORA-05-4.txt

## ORA-05-C1
Pass. The reviewer independently parsed DOCX tables 1–4, mapped S1A pairs, S1B products and S2 sample IDs and matched all 657 primary, long and wide cells including ordinals and locators. A temporary rerun and cmp reproduced the CSV.

## ORA-05-C2
Pass. There are 53 laboratory and 20 field profiles, with nine and five displayed zeros respectively. Missingness categories and profile sums were independently counted. Lipid analysis paragraph 3, the foodstuff distribution section paragraph 1, Fig. 2, S2 and Fig. S3 support the denominator and dependence discussion.

## ORA-05-C3
Pass. All 18 archive status strings match the source archive; nine Bondetti peak labels are usable within method. Cross-study structural equivalence remains unresolved. The reviewer checked the corrected section-heading locator at 44512ec directly in the article XML.

Checks included a separate Python WordprocessingML/CSV comparison, temporary regeneration, git diff --check, sha256sum, recovery verification and queue check. All passed. The review concerns printed cells. Raw chromatographic signals, standards and the original worker’s transcription process were unavailable for independent reconstruction.
