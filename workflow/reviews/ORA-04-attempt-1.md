ORA-04 · attempt 1 · fresh_context · pass
Base aaa4b33e94165e12ed1e414176ec33880824bc98; final candidate 1b734b9.
0a60472cce0e33d5f87338b1ed42ad2316383dc65fc81d03cab176b030cd6245  analysis/audits/treatment_cells.py
6808b5d54a06d10fbe62ba80c455b3cd9f123b9f1864ceaf6e9f0a6147dccdc9  data/audit/ORA-04-treatment-cells.csv
bb148e7c686749bcb67060f893c88ffb34eac3e3da0f258835ea6ef8c99a505f  docs/audits/ORA-04-treatments.md
0ba86167b97d15b485c563c3ae24e57dfbe9496d625c90e7e0bad6de766db38f  workflow/logs/ORA-04-1.txt
c86a0126f6ffc48bde79c63dab173a807d837dc3d863c8c93baae12e49c9cd49  workflow/logs/ORA-04-2.txt
df739f2ca24d15547f2591729fc1ac3a1935e42a9d55a4650e416d8f0588f322  workflow/logs/ORA-04-3.txt
fd589d0e54ed695fe1f6c01f697cd9bb3a2ce2b00ad9e4a162ab914727821730  workflow/logs/ORA-04-4.txt

## ORA-04-C1
Pass. The reviewer independently parsed DOCX and JATS, verified the freeze digest, all 1,725 fields and all 53 derived E/H ratios, with maximum absolute error 0.000492. The numeric A–I and chain-ratio cells include 38 displayed zeros.

## ORA-04-C2
Pass after correction. Initial review of bfb23cc identified the omitted “evacuated” description and incomplete subclass provenance. The reviewer rechecked the revised generator, cell output and memo at 1b734b9, including the eight sealed-arm records, duplicate pure-acid heatings, food group counts and workup limitations.

## ORA-04-C3
Pass. Independent schema and row comparison found changes to powder amounts, C20 statuses and notes on 18 rows of the alternate 75-row file. The 59-row file includes field entries. The reviewer verified the source mass conflict in four arm records and the one-hour open rapeseed entry. Exact gas history, charge, injection counts and replication of foods remain unresolved.

The reviewer ran git diff --check, the recovery and workflow checkers, sha256sum, an independent Python XML/CSV check and a temporary-directory rerun of treatment_cells.py with byte comparison. All exited zero.
