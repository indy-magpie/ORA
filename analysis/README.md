# Analysis — reviewed implementation pending

The historical Bondetti scripts were recovered, not rewritten. See
`recovered/bondetti/README-2.md` for their original intended sequence:
00 data QA, 01 pure precursors, 02 reaction environment, 03 mixture comparison,
04 robustness, 05 effective precursor weights, 06 identifiability.

The original `apaa_common.py` expects sibling `data/` and `out/` directories and
contains fallbacks to old absolute `/mnt/user-data/` paths. Script 02 and later
steps can use preceding outputs. Do not assume the historical README's claim
that each script reads only CSV inputs fully describes those dependencies.

For the present supported operation run, from the repository root:

```sh
python scripts/run_recovered_qa.py
```

This runs only the recovered `00_data_QA-1.py`, with its companion loader and
the four hash-matched CSVs. It does not run or approve scripts 01–06. The earlier
`00_data_QA.py` and both `03_linear_mixture_null.py` variants remain archived;
their filenames do not establish which analysis should be adopted.

The QA requires NumPy and pandas. The wider recovered analysis also imports
SciPy and Matplotlib, but its historical versions and complete environment are
unavailable. No full-analysis lock file or reproducibility claim is supplied.

Next work: review the scripts against the research questions and primary data,
choose and document the mixture implementation, and port reviewed copies here
with explicit input/output paths. Record each change from the archived hash.
Do not silently fix historical files or present new results as old ones.

The experimental bridge script is in `recovered/integration/`. Its supporting
bundle is incomplete and partly mismatched; it is not a supported run target.
The network builder and validator named in historical notes remain unavailable.
