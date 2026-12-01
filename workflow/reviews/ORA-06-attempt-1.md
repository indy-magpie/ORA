ORA-06 · attempt 1 · fresh_context · pass
Base 1cf9bb4; candidate d019c0f
4475274bed58875ca746412ebebee59bde0326303654c345df66e50e69812472  analysis/audits/field_cells.py
3d19bf71158b9779210cd52d1f43c37c9446fbad888de572487853bf876ab7a3  data/audit/ORA-06-field-cells.csv
6c3def782ce208c5edc475188cbc1316a64dcb8f14d7891a4cddf1276003d33f  docs/audits/ORA-06-field-samples.md
0c95d21123916c9fe27fdb479b009171c55261746bf1f01feeaf255ae15d2899  workflow/logs/ORA-06-1.txt
df739f2ca24d15547f2591729fc1ac3a1935e42a9d55a4650e416d8f0588f322  workflow/logs/ORA-06-2.txt
fd589d0e54ed695fe1f6c01f697cd9bb3a2ce2b00ad9e4a162ab914727821730  workflow/logs/ORA-06-3.txt

## ORA-06-C1
Pass. The reviewer independently parsed Word tables 3–4 and checked all 969 audit entries. There were 180 printed isomer values and 20 calculated E/H ratios (maximum absolute difference 0.000488). The nine skimming corrections and buried blank conflict were verified against the DOCX.

## ORA-06-C2
Pass. Methods paragraph 3 supports the pot and burial design. The 12 inferred group labels and detection tokens agree with the primary material. Donor relationships and a numerical detection limit remain unavailable.

## ORA-06-C3
Pass. Three source ratios and the paper’s Fig. 5 discussion agree with the scope and attribution of the memo. No archaeological specimen is included in the S2 dataset.

Recovery and workflow checks, git diff --check, direct Python DOCX/XML/CSV checks and isolated regeneration with byte comparison all passed.
