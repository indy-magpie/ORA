# Results

No scientific analysis is accepted or reproduced by this scaffold. A dated
`*-recovery-qa/` folder, if present, records only the recovery check and execution
of the old data-QA script. It does not validate the publications, transcription
accuracy, chemistry or statistical conclusions.

For each future scientific run use a new directory, such as
`<date>-<short-label>/`, containing a `RUN.md`, environment/version record,
commands and logs, input and output checksums, and generated tables. Record the
Git commit used; if it is not clean, retain the exact patch. Explain output
tolerances and limitations. See `docs/reproducibility.md`.

Never overwrite an accepted run to conceal a changed result. Disposable trials
belong under ignored `work/`.
