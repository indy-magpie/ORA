ORA-08 · attempt 1 · fresh_context · pass
Base bec4e2a9732c97822b9e41862e2348930c7621ed; candidate a5787f8; generating commit 7566ffb.
Reviewed output hashes:
8290071a34d5113fe1ff5d1faa0e611e9a3ba45226148034749a482b8c94df5d  analysis/reviewed/check_numerics.py
4bb3df884d1079d5e7e8ccdd5852f913791b57661b0e5603d1c2fb44c8bee47c  analysis/reviewed/compare_archive.py
13cd06adf71cddf0c1c66e769de59f80a14e5adddf6664b8a4472b3cfd9511b4  analysis/reviewed/inputs.py
28012b37d3450b8bfa96bfe657dcf6a149a5a515fdaa0b4e7ff2047eeee2de40  analysis/reviewed/models.py
feb49588fa096cf58785f98166567ace6e2e6b3d7338337a3b38ef534cd1a62a  analysis/reviewed/run.py
29cd852bcaf592b18daa91764cf696e11b4e284593bc123bd2c9b848f1bcddd1  analysis/reviewed/README.md
44f8cdc4120de71278a5b2225c46d2feb6a0d519a5e7d0fefbdd70b1f959aded  analysis/reviewed/requirements.lock
f7da3a39b19af07bc40bc01576ee172db018be4fa11668357df61ed693ca2c9f  analysis/reviewed/inputs.sha256
6a9b77c01bcc30e75885b5592f5b8eb1146613d9e764e6ad57ac52f3f84de044  results/2026-12-01-bondetti-reviewed/outputs.sha256
f8933a2db330daa15b283ead62614f474b82eccf185d62bf09c10a9d736a28bb  results/2026-12-01-bondetti-reviewed/README.md
c7d58950ebb5437dbfb82bc4312ad89f2c5a44aeb937bca960f13d867ba414b9  workflow/logs/ORA-08-1.txt
df44a8aaeee47bd2d73d37ac4818ac4b81b269071ed458017f07eee3ac472c68  workflow/logs/ORA-08-2.txt
0b83860299ca0b351c7681bd55b2f671f28645d2ffaf7d09801b920da67bc642  workflow/logs/ORA-08-3.txt
f4509300282d47a17a83e8c247bfa89881f2977f183650c2e2e5e918987610a4  workflow/logs/ORA-08-4.txt
df739f2ca24d15547f2591729fc1ac3a1935e42a9d55a4650e416d8f0588f322  workflow/logs/ORA-08-5.txt
fd589d0e54ed695fe1f6c01f697cd9bb3a2ce2b00ad9e4a162ab914727821730  workflow/logs/ORA-08-6.txt
c54ed78e76bf4c81f5c786502ee4c155fe2b515595212f495e3816038f8cf0d4  workflow/logs/ORA-08-archive-1.txt

## ORA-08-C1
Pass. The reviewer inspected the implementation, accepted audits, JATS methods and the primary DOCX tables. Six reference heatings, 39 unique S1B/S3 joins, source missingness, S3 shortfalls and the field-data exclusions agree.

## ORA-08-C2
Pass. The reviewer reran the declared program in a new destination and reproduced the 16 CSV hashes in the reviewed output manifest. The lock passed pip check. Main inputs and model implementation match the generating commit.

## ORA-08-C3
Pass. An independent ElementTree/Fraction calculation used primary S1 and S3 cells to reproduce M0, withheld means, held-out predictions using recorded coefficients, and the optimum of each per-food simplex TVD fit (independent line-intersection enumeration). Maximum per-food loss differences were below 6.1e-13. The 270 °C/1 h tube contrast yielded 202/1001. Archived 01 and 03-2 calculations reproduced three keyed error columns to within 4.78e-13.

The reviewer ran git diff --check, the recovery and workflow checks, sha256sum -c, pip check, check_numerics.py, run.py and compare_archive.py, plus independent XML/CSV arithmetic. All exited zero. Raw chromatograms, independent population replicates, absolute efficiencies, original execution records and a proof of global M1 optimality remain unavailable.
