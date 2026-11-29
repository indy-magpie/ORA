# -*- coding: utf-8 -*-
"""Shared loading and compositional-data helpers for the Bondetti 2021 analysis.

Kept deliberately thin: loading, missingness handling, and the compositional
primitives. No analysis lives here.
"""
from pathlib import Path
import numpy as np
import pandas as pd

ISOMERS = list("ABCDEFGHI")

# Every code that may legitimately appear in place of a value. Anything else in a
# value column is a defect, not a missing value.
MISSING_CODES = {
    "NOT_REPORTED",      # source does not state it
    "NOT_APPLICABLE",    # no APAAs formed, so no distribution exists
    "NOT_IN_SUPPLEMENT", # arm exists but the supplement carries no value for it
    "NOT_OBTAINABLE",    # present but too low in abundance to quantify (source's "?")
}

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)


def _find(name):
    for d in (HERE / "data", HERE, Path("/mnt/user-data/outputs"), Path("/mnt/user-data/uploads")):
        p = d / name
        if p.exists():
            return p
    raise FileNotFoundError(f"{name} not found; put the CSVs in {HERE / 'data'}")


def load(name):
    return pd.read_csv(_find(f"bondetti2021_{name}.csv"), dtype=str, keep_default_na=False)


def numeric(df, cols):
    """Coerce columns to float, leaving recognised missing codes as NaN.
    Returns (frame, dict of unrecognised strings) so callers can fail loudly."""
    out = df.copy()
    junk = {}
    for c in cols:
        s = out[c].astype(str).str.strip()
        bad = sorted({v for v in s.unique()
                      if v not in MISSING_CODES and v != ""
                      and not _isfloat(v)})
        if bad:
            junk[c] = bad
        out[c] = pd.to_numeric(s.where(~s.isin(MISSING_CODES)), errors="coerce")
    return out, junk


def _isfloat(v):
    try:
        float(v)
        return True
    except ValueError:
        return False


def compositions(df, cols=ISOMERS):
    """Rows with a complete 9-part composition, renormalised to sum to 1."""
    d, _ = numeric(df, cols)
    m = d[cols].notna().all(axis=1)
    X = d.loc[m, cols].to_numpy(float)
    return d.loc[m].reset_index(drop=True), X / X.sum(axis=1, keepdims=True)


def replace_zeros(X, dl=0.0005):
    """Multiplicative replacement of essential zeros (Martin-Fernandez et al.).
    dl is expressed as a proportion; 0.0005 = 0.05 percentage points, half the
    0.1 pp rounding unit the source reports to."""
    X = np.asarray(X, float).copy()
    Z = X == 0
    if not Z.any():
        return X
    n_zero = Z.sum(axis=1, keepdims=True)
    X[Z] = dl
    scale = 1 - n_zero * dl
    X = np.where(Z, X, X * scale)
    return X / X.sum(axis=1, keepdims=True)


def clr(X, dl=0.0005):
    Y = replace_zeros(X, dl)
    L = np.log(Y)
    return L - L.mean(axis=1, keepdims=True)


def aitchison(a, b, dl=0.0005):
    return float(np.linalg.norm(clr(np.atleast_2d(a), dl) - clr(np.atleast_2d(b), dl)))


def tvd(a, b):
    """Total variation distance, 0-1. Robust to zeros, no transform needed."""
    return float(np.abs(np.asarray(a) - np.asarray(b)).sum() / 2)


def hellinger(a, b):
    return float(np.linalg.norm(np.sqrt(a) - np.sqrt(b)) / np.sqrt(2))


def bray_curtis(a, b):
    a, b = np.asarray(a), np.asarray(b)
    return float(np.abs(a - b).sum() / (a + b).sum())


def euclid(a, b):
    return float(np.linalg.norm(np.asarray(a) - np.asarray(b)))


DISTANCES = {"aitchison": aitchison, "total_variation": tvd,
             "hellinger": hellinger, "bray_curtis": bray_curtis, "euclidean": euclid}


def pdist(X, fn):
    n = len(X)
    D = np.zeros((n, n))
    for i in range(n):
        for j in range(i + 1, n):
            D[i, j] = D[j, i] = fn(X[i], X[j])
    return D


def food_class(row):
    g = row.get("commodity_group", "")
    if "Aquatic" in g:
        return "aquatic animal"
    if "Terrestrial animal" in g:
        return "terrestrial animal"
    if "Leafy" in g:
        return "leafy plant"
    if "Terrestrial plant" in g:
        return "non-leafy plant"
    return "other"


def banner(title):
    print("\n" + "=" * 72 + f"\n{title}\n" + "=" * 72)


def save(fig, name):
    p = OUT / name
    fig.savefig(p, dpi=150, bbox_inches="tight")
    print(f"  figure -> {p.name}")
    return p
