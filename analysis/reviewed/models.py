"""Compositional distances and constrained mixture fits used in the reviewed run."""
import numpy as np
from scipy.optimize import linprog, minimize, nnls


def close(x):
    x = np.asarray(x, dtype=float)
    total = x.sum(axis=-1, keepdims=True)
    if np.any(~np.isfinite(x)) or np.any(x < 0) or np.any(total <= 0):
        raise ValueError("Invalid composition")
    return x / total


def tv(x, y):
    return np.abs(x - y).sum(axis=-1) / 2


def clr(x, replacement):
    x = close(x)
    zeros = x == 0
    mass = zeros.sum(axis=-1, keepdims=True) * replacement
    if replacement <= 0 or (mass >= 1).any():
        raise ValueError("Invalid zero replacement")
    logx = np.log(np.where(zeros, replacement, x * (1 - mass)))
    return logx - logx.mean(axis=-1, keepdims=True)


def simplex_fit(y, end):
    # Variables are three weights followed by one absolute-error slack per peak.
    n, k = end.shape
    a = np.column_stack((end.T, -np.eye(k)))
    b = np.column_stack((-end.T, -np.eye(k)))
    result = linprog(np.r_[np.zeros(n), np.ones(k)/2], A_ub=np.vstack((a, b)),
                     b_ub=np.r_[y, -y], A_eq=[np.r_[np.ones(n), np.zeros(k)]],
                     b_eq=[1], bounds=(0, None), method="highs")
    if not result.success:
        raise RuntimeError(result.message)
    w = result.x[:n]
    if not np.isclose(tv(y, w @ end), result.fun, atol=1e-8) or abs(w.sum()-1) > 1e-8:
        raise ValueError("Invalid simplex fit")
    return w


def normalized_nnls(y, end):
    return close(nnls(end.T, y)[0])


def fit_coefficients(x, w, end):
    def loss(logk):
        return tv(x, close(w * np.exp(np.r_[0., logk])) @ end).mean()
    limit = np.log(1000.)
    fits = [minimize(loss, start, method="Nelder-Mead", bounds=[(-limit, limit)] * 2,
                     options={"maxiter": 1800, "xatol": 1e-7, "fatol": 1e-10})
            for start in [(0., 0.), (1., -1.), (-1., 1.)]]
    if any(not f.success or not np.isfinite(f.fun) for f in fits):
        raise RuntimeError("M1 optimizer failed on one or more starts")
    best = min(fits, key=lambda f: f.fun)
    return np.exp(np.r_[0., best.x]), max(f.fun for f in fits)-best.fun, bool(np.any(abs(best.x) >= limit-1e-6))


def fold_group(product):
    for name, members in {
        "red deer": ("Red Deer1", "Red Deer2"), "salmon": ("Salmon Oil", "Salmon Fat"),
        "walnut": ("Walnut", "Walnut Oil"), "leek": ("Leek leave", "Leek white part"),
        "carrot": ("Carrot", "Carrot leave"), "rice": ("Rice Bran Oil", "Rice grain")
    }.items():
        if product in members:
            return name
    return product
