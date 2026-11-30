ORA-01 · attempt 1 · fresh_context · pass
Baseline 062dc76497e7f7355ca2b878836d122783d17c50
Reviewed SHA-256 values follow.
5ed4b747d9e534d4b83111374164b7fd699e5e8c911c51fe85f541a46f932a20  docs/audits/ORA-01-baseline.md
df739f2ca24d15547f2591729fc1ac3a1935e42a9d55a4650e416d8f0588f322  workflow/logs/ORA-01-1.txt
b03e1a56c65cad40a1e7823d6b6432d140fa42a43ac00985fca39eccfdc4a2bf  workflow/logs/ORA-01-2.txt
fd589d0e54ed695fe1f6c01f697cd9bb3a2ce2b00ad9e4a162ab914727821730  workflow/logs/ORA-01-3.txt
96c50f973c29cd49751e66affe458140cca014ae391659320e9468847944d1dc  workflow/logs/ORA-01-4.txt
868a8fbd5289528c0536f0e6b5b3975b4918dcaf901f292f8dac4a7ce1a32211  workflow/logs/ORA-01-5.txt

## ORA-01-C1
Pass. The separate reviewer reran python scripts/verify_recovery.py (38/38) and the protected-path git diff in log 2 (empty).

## ORA-01-C2
Pass. The reviewer inspected the five headers, four freeze digests, three treatment variants, freeze comparison, conflicting passages at README-4.md lines 114 and 172 and workbook placeholder text. No reviewed observations were present.

## ORA-01-C3
Pass. The reviewer checked all dependencies and the provenance and reproducibility documents, reran python scripts/check_workflow.py check (13 consistent), python -m unittest discover -s tests -v (11 pass) and .venv/bin/python scripts/run_recovered_qa.py (28 pass, 0 fail, 1 warning). All exited zero. Decimal sums of the three C18 fields for Cod Liver Oil, Salmon Fat, Salmon Oil and Hazelnut Oil were 91.7, 98.8, 97.9 and 98.4. Line 128 of the historical QA script prints the maximum against the worst row. Primary transcription, denominator and independence remain to be checked.
