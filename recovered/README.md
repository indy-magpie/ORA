# Recovered working files — unreviewed scientific content

These files were recovered on 24 October 2026 from existing project artifacts.
They are copied byte for byte, with original filenames. They are **not newly
extracted literature data**, and recovery does not validate their scientific
claims, bibliographies, methods or earlier source-access assertions.

| Folder | Contents |
| --- | --- |
| `bondetti/` | Published-data transcriptions, original freeze manifest, analysis scripts, helper and historical README. Includes earlier/alternative files with their original suffixes. |
| `network/` | Compound, reaction, evidence and isomer-assignment tables; v0.7-labelled historical README and later integration notes. |
| `integration/` | Experimental bridge script, precursor matrices, claims, material/experiment tables and v0.8-labelled integration manifest. This is an incomplete, partly mismatching bundle. |
| `literature/` | Original `APAA_reference_corpus.xlsx`, retained as an unreviewed bibliography artifact. |

The suffixes `-1`, `-2` and `(1)` are retained filenames, **not verified version
numbers**. Do not choose the highest suffix and assume a complete release. The
historical READMEs contain corrections alongside older statements; read them as
records of development, not current conclusions.

`docs/recovery_manifest.csv` records each imported path, original filename,
source-artifact creation time, byte count, hash and (where applicable) CSV row
count. A hash establishes identity of bytes, not truth or source fidelity.
Identical alternate filenames were deduplicated for the field/isomer/precursor
tables and the two thesis experiment tables; aliases are recorded in the inventory.

Do not edit this archive to make an analysis pass. Put documented corrections
in `data/` and reviewed code in `analysis/`, retaining a mapping to the original
filename, row identifier and hash. The helper in `scripts/` stages temporary
copies when the original code requires particular names and directories.
