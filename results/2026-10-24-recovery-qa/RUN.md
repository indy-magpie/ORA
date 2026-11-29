# Recovery and historical data-QA execution

- Date: 24 October 2026.
- Scope: integrity of recovered files and execution of the original Bondetti
  data-QA script. **No scientific reanalysis or primary-source verification.**
- Context: run during repository initialization, before its first Git commit.
  Use the initialization commit containing this record as the checkout reference;
  exact helper/input bytes are separately recorded in `setup_scripts.sha256`
  and `inputs.sha256`. No pre-existing source commit is claimed.
- Commands from the repository root: `python scripts/verify_recovery.py`, then
  `python scripts/run_recovered_qa.py`. The second command calls the verifier
  again and runs `python 00_data_QA.py` inside a fresh ignored working directory.
- Inputs: unchanged archived QA script, loader, original manifest and the four
  CSVs matching that manifest. `run.json` records the temporary filename mapping;
  paths in `inputs.sha256` refer to that staged layout.
- Environment: Python 3.12.14; exact runtime/platform and QA dependency versions
  recorded in `environment.json`. This was the available recovery environment,
  not a newly installed clean environment or the recovered historical environment.
- Outcome: archive integrity check passed for 38 imported files; QA exit code 0,
  with 28 PASS, 0 FAIL, 1 WARN. See `00_qa_report.csv` and `qa.log`.
- Warning: the precursor composition closure check flagged four rows. The
  inherited diagnostic prints an inconsistent value after “worst”; see
  `docs/recovery.md`. The archived script and output are preserved unchanged.
- Limit: successful internal checks do not validate source transcription,
  mechanistic inference, statistical methods or archaeological attribution.

`outputs.sha256` checks the files in this report directory except itself.
Re-execution may change platform information and temporary directory names;
compare the QA status table and declared inputs rather than assuming all logs
from different environments are byte-identical.
