# Bondetti 2021 APAA analysis

**Dataset version 1.0, frozen 2026-08-11.** The CSVs in `data/` are the frozen
source. `data/MANIFEST.v1.0` records their sha256 hashes and `00_data_QA.py`
FAILS if any of them drift, so the freeze is enforced rather than declared. All
subsequent analytical change belongs in scripts. The only legitimate reason to
edit `data/` is a discovered transcription error, and that requires re-running
the freeze and bumping the version.

Seven scripts, run in order. Each reads only CSVs and writes only to `out/`.

```
python3 00_data_QA.py                      # exits 1 on any FAIL
python3 01_pure_precursors.py
python3 02_reaction_environment.py
python3 03_linear_mixture_null.py
python3 04_robustness.py
python3 05_effective_precursor_weights.py
python3 06_endmember_identifiability.py
```

`apaa_common.py` holds loading, the missingness vocabulary and the compositional
primitives (zero replacement, CLR, five distance measures). No analysis in it.

Provenance: Bondetti et al. 2021, Archaeometry 63(3):594-608, Tables 1, S1A,
S1B, S2, S3. CC-BY.

## Terminology
- **Relative effective precursor contribution** — how strongly a measured
  precursor behaves as if it contributes to the observed profile. NOT a
  conversion efficiency. The source gives compositional percentages and no
  absolute yields, so no efficiency is recoverable and none is claimed.
- **Reference replicate discrepancy** — the distance between the two runs of a
  pure precursor. A discrepancy between two preparations, not an estimate of
  measurement noise; two runs cannot separate the two.

## Standing caveats
- Two replicates per pure precursor. Every uncertainty figure is a range with
  one degree of freedom, not a variance.
- No absolute yields anywhere, so no conversion or mass balance is computable.
- Isomer distributions exist only for the with-ceramic arm.
- Table S3 carries C18 UFAs only; its rows close to 91.7-100.1%.
- Endmember identifiability (script 06) is conditional on the three measured
  C18 UFAs being the relevant inputs. A fourth contributor would lie outside
  the endmember span and its signal would be redistributed across the three
  fitted weights.
- M2 in script 05 is fitted to the food it predicts. It is an attainable-fit
  ceiling, not a predictive model, and is labelled as such throughout.
