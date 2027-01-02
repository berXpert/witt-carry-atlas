"""Automatic change of basis and adapters for pre-existing implicit matrices."""
from operator import index

import numpy as np

from . import rotations, symmetry
from .cycles import Layout
from .levels import Levels


def _real(a):
    a = np.asarray(a)
    if a.dtype.kind not in "biuf":
        raise TypeError("expected a real numeric array")
    if a.dtype.kind in "iu" and a.size and (int(a.max()) > 2**53 or int(a.min()) < -2**53):
        raise ValueError("integer too large for float64 conversion")
    if not np.isfinite(a).all():
        raise ValueError("expected finite entries")
    return a


def _ternary(n):
    while n > 1 and n % 3 == 0:
        n //= 3
    return n == 1


def _compile(n, sign, label, samples, status, multiplier):
    if not 2 <= n <= 1_000_000:
        raise ValueError("cycle plans support sides from 2 to 1,000,000")
    ids = np.arange(n)
    p = (2*ids if multiplier else ids+1) % n
    return Layout(p).encode(samples, sign, label, status)


def from_table(table, *, status="rule"):
    """Compile A[i,j] = table[(i*j) % n] at n=3**m without a dense array."""
    a = _real(table)
    if a.ndim != 1 or not _ternary(len(a)):
        raise ValueError("expected a vector of length 3**m")
    return _compile(len(a), -1, "modular-product", lambda i,j: a[i*j % len(a)], status, True)


def from_model(model):
    """Read an existing rule by its public attributes. Never request a dense matrix."""
    status = "sampled" if getattr(model, "status", None) == "sampled" else "rule"
    rule = getattr(model,"rule",model)
    kind = getattr(rule,"kind",None)
    if kind == "digital":
        return Levels.from_coefficients(rule.coefficients, radix=rule.radix,
                                        order=rule.order, status=status)
    if kind is None and hasattr(rule, "coefficients") and hasattr(rule, "depth"):
        if getattr(rule,"modulus",None) is not None:
            raise ValueError("contrast eigenvalues require characteristic zero")
        return Levels.from_coefficients(rule.coefficients, status=status)
    if kind == "modular-product" and _ternary(rule.shape[0]):
        return from_table(rule.values, status=status)
    if kind not in ("difference","sum","unit-orbit"):
        return None
    n = index(rule.shape[0])
    mult = kind == "unit-orbit"
    if mult and not _ternary(n):
        return None
    sign = rule.sign if mult else (1 if kind == "difference" else -1)

    def samples(rows, j):
        return _real([rule[int(i),j] for i in rows])
    return _compile(n, sign, kind, samples, status, mult)


def discover(source, *, tol=1e-10, method="auto"):
    """Search a real dense matrix or consume a compatible implicit rule.

    A dense cycle fit verifies exact permutation symmetry before conversion.
    Otherwise, try local rotations and validate the global residual. Return
    None if no supported compact representation is found.
    """
    if method not in ("auto","cycles","rotations"):
        raise ValueError("method must be auto, cycles or rotations")
    if not 0 <= tol < 1:
        raise ValueError("tol must be in [0,1)")
    if not isinstance(source, (np.ndarray, list, tuple)):
        if method != "auto":
            raise ValueError("method selection requires a dense matrix")
        return from_model(source)
    a = _real(source)
    if a.ndim != 2 or len(a) < 2 or a.shape[0] != a.shape[1]:
        raise ValueError("expected a square matrix of side at least two")
    n = len(a)
    if method != "rotations":
        result = symmetry.find(a)
        if result is not None:
            p, sign, label = result
            layout = Layout(p)
            # Do not build an almost-dense array of complex coefficients.
            if layout.size*2 <= n*n and len(layout.cycles) <= 128:
                return layout.encode(lambda i,j:a[i,j], sign, label, "verified")
    if method != "cycles":
        return rotations.fit(a, tol=tol)
    return None
