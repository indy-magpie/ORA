ORA-03 · attempt 1 · fresh_context · pass
Base df1ee30588adbc42b6359de3eabb59ca40327d94; candidate 0ab2ad8b98d99806d2918cb012d5e46291cea940
7a9dbdb04ae5c97e5bab4d82503283e718b498f63c82e5fb2714618f67d96e81  analysis/audits/precursor_cells.py
239486a6c850c3958b953a2b1ad7faa4a883f18e0a59a76b9e1b09d290f17928  docs/audits/ORA-03-precursors.md
3e8512d712b391e3f8e2c38010be3b683263bd1d23021ee1d0b24d977cc364b7  data/audit/ORA-03-precursor-cells.csv
7280acda49aba8e0e127afd0abb265c02e0e3e0e92f31bfb8761142ce48ba751  workflow/logs/ORA-03-1.txt
df739f2ca24d15547f2591729fc1ac3a1935e42a9d55a4650e416d8f0588f322  workflow/logs/ORA-03-2.txt
fd589d0e54ed695fe1f6c01f697cd9bb3a2ce2b00ad9e4a162ab914727821730  workflow/logs/ORA-03-3.txt

## ORA-03-C1
Pass. Independent XML DOM, CSV and exact Fraction checks verified all source keys, groups, displayed values, sums and locators across 39 products and 117 cells.

## ORA-03-C2
Pass. Independent sums were 91.7, 98.8, 97.9 and 98.4 for the four listed products. All deviations exceed the 0.15 point nearest-tenth bound. The review traced the 100.1 warning display to the historical script at line 128 and its recorded QA output.

## ORA-03-C3
Pass. The reviewer read the caption, headers and article discussion. All 117 entries are populated, with three C18:3 zeros. The denominator, S3 replicate count and cause of shortfalls remain unresolved. An isolated regeneration of precursor_cells.py produced an identical CSV and log output. Git diff, diff --check, sha256sum, recovery and workflow checks passed.
