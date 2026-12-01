# Release-candidate inventory and reproducibility

The paper draft uses two figures and the following supplementary records. The accepted reports identify the historical artifact commits and SHA-256 digests. The tracked CSVs are sufficient to regenerate the numerical outputs and graphics. A renewed check of the printed experimental records requires lawful access to the source files.

| Package item | Generating inputs or source of record |
| --- | --- |
| [Draft](README.md) and [claim table](claims.md) | Author-facing text with primary locators and accepted result references. |
| [Principal mechanism figure, DOT and SVG](../../results/2026-12-01-ring-network/README.md) | Five provenance tables in data/network and data/literature. [ORA-11 report](../../workflow/reports/ORA-11-attempt-1.json) |
| [Laboratory profiles, models and sensitivity results](../../results/2026-12-01-bondetti-reviewed/README.md) | Sixteen machine-readable result tables. Four freeze-matched CSVs and four audited inputs are identified by [SHA-256](../../analysis/reviewed/inputs.sha256). [ORA-08 report](../../workflow/reports/ORA-08-attempt-1.json) |
| [Supplementary prediction-error figure and five plotted or supporting tables](../../results/2026-12-01-bondetti-robustness/README.md) | Uses the accepted 16-table result manifest. [ORA-09 report](../../workflow/reports/ORA-09-attempt-1.json) |
| [Mechanism audit](../audits/ORA-10-mechanism-sources.md) and [integration exclusions](../audits/ORA-12-integration.md) | Full source passages checked for the two ring claims, with separate limits on the unreproduced thesis bridge. [ORA-10 report](../../workflow/reports/ORA-10-full.json) · [ORA-12 report](../../workflow/reports/ORA-12-attempt-1.json) |

## Repeating the selected outputs

Use a fresh checkout of the research branch on Linux x86-64, CPython 3.12, Graphviz dot 2.42.4, DejaVu Sans and GNU coreutils. From its root, create an environment, install the analysis lock and pass a new output directory to the driver. The driver checks the numerical controls, the 16 regenerated CSVs, the five supplementary CSVs and PNG, and compares both network files byte-for-byte. The figures use the regenerated model output and the tracked source-checked network tables, respectively.

```sh
python3.12 -m venv /tmp/ora-paper-env
/tmp/ora-paper-env/bin/python -m pip install --only-binary=:all: -r analysis/reviewed/requirements.lock
PATH=/tmp/ora-paper-env/bin:$PATH bash docs/paper/regenerate.sh /tmp/ora-paper-results
```

The fresh-checkout test at `0cf62d0` used the existing locked Python environment. Four numerical controls passed and all selected regenerated files matched. [Environment record](../../workflow/logs/ORA-13-reproduction-2.txt) · [Results of the fresh run](../../workflow/logs/ORA-13-reproduction-3.txt)

## Source access and author decisions

- **Bondetti source check.** Restore the Europe PMC article XML and supplementary Word file for PMC8247306 using the URLs, filenames and hashes in the source manifest. The supplement contains the tables used for the numerical audit. [Manifest](../../data/raw/source_manifest.csv)
- **Mechanism source check.** Obtain the Dobson and Destaillats–Angers articles from the author-supplied copies or through the DOI records. Place them at the private paths in the reference table; verify SHA-256 and page counts before inspecting Dobson pp. 102–109 and the review pp. 768–769. The PDFs are outside the release inventory. [Reference records](../../data/literature/references.csv) · [File identities](../../workflow/logs/ORA-10-full-1.txt)
- **Outstanding evidence.** The separate thesis bridge requires the original methods, charge and supporting tables, together with matching implementation files for a historical reproduction. Its outputs are excluded. [Reconciliation record](../audits/ORA-12-integration.md)
- **Author decisions before dissemination.** Approve scientific wording, authorship, acknowledgements, and whether to include the proposed intermediate experiment. Determine reuse rights for extracted literature data and recovered code, choose software and data licences, and decide on venue, deposition, version tag and publication. This inventory records a reviewed draft candidate. Publication approval remains with the author.
