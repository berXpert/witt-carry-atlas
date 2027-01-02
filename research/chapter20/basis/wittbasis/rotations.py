"""Learn a fast orthogonal change of basis from a dense real operator.

Assume A = Q diag(d) Q.T for Q the tensor product of m small orthogonal
matrices Q_k (local size 2 or 3). The n spectral values in d are unrestricted.
Freeze every row and column digit except position k. Each resulting b by b
slice is a weighted sum of outer products of columns of Q_k. Thus all
slices at position k are symmetric and share one orthogonal eigenbasis.

A nonscalar slice with distinct eigenvalues fixes the local directions up
to signs and order. In a repeated two-dimensional eigenspace we project
all slices there and choose a second nonscalar slice, if any. If the slices
are all scalar there, any orthonormal basis of that space works. Recovering
such local directions at every site makes the transformed matrix diagonal
since any differing row and column digits force a zero entry. This proves
recovery in exact arithmetic under the model assumption.

The implementation certifies a numerical candidate by computing the entire
transformed matrix. Its relative off-diagonal Frobenius norm is the relative
reconstruction error up to rounding. This needs O(n**2) workspace and
O(b*m*n**2) work. The plan stores n + m*b**2 real scalars, and applies in
O(b*m*n) work to a vector. No dense eigenvector matrix is formed.
"""
from dataclasses import dataclass
from operator import index
from typing import Optional

import numpy as np


def _real(x):
    a = np.asarray(x)
    if a.dtype.kind not in "biuf":
        raise TypeError("expected real numeric data")
    a = a.astype(np.float64, copy=False)
    if not np.isfinite(a).all():
        raise ValueError("expected finite data")
    return a


def _layout(n):
    for b in (2, 3):
        q, m = n, 0
        while q > 1 and q % b == 0:
            q //= b
            m += 1
        if q == 1 and m >= 2:
            return b, m
    return None


def _split(slices):
    """Find one informative symmetric slice, ignoring its scalar component."""
    b = slices.shape[1]
    strength, pivot = 0.0, 0
    for i in range(1, b):
        delta = np.abs(slices[:, i, i] - slices[:, 0, 0])
        p = delta.argmax()
        if delta[p] > strength:
            strength, pivot = delta[p], p
        for j in range(i):
            delta = np.abs(slices[:, i, j] + slices[:, j, i])
            p = delta.argmax()
            if delta[p] > strength:
                strength, pivot = delta[p], p
    if not strength:
        return np.eye(b)
    block = slices[pivot]
    centered = (block + block.T)*0.5 - block[0, 0]*np.eye(b)
    values, q = np.linalg.eigh(centered)
    if b == 3:
        # The largest spectral gap isolates one direction even when the
        # other two eigenvalues coincide. Refine that pair in its own plane.
        j = int(np.argmin(np.diff(values)))
        plane = q[:, j:j+2]
        q[:, j:j+2] = plane @ _split(plane.T @ slices @ plane)
    return q


def _learn(a, b, m):
    n = len(a)
    basis = []
    for k in range(m):
        before = b**k
        after = n // (b*before)
        axes = a.reshape(before, b, after, before, b, after)
        slices = axes.transpose(0, 2, 3, 5, 1, 4).reshape(-1, b, b)
        q = _split(slices)
        q.flags.writeable = False
        basis.append(q)
    return tuple(basis)


def _pass(x, basis, inverse=False):
    # Move the leading digit to the back at each step. After m steps the
    # vector's digits are back in order. For matrices the two axes switch.
    n = len(x)
    for q in basis:
        x = x.reshape(len(q), -1).T @ (q.T if inverse else q)
    return x.reshape(-1, n)


def fit(a, *, tol=1e-10):
    """Fit a tensor eigenbasis or return None on unsupported shape or residual.

    Require a real square matrix of side 2**m or 3**m, m >= 2. Validation
    is relative to the original matrix in Frobenius norm. The zero matrix
    has residual zero by convention. Integer data are converted to float64.
    """
    tol = float(tol)
    if not np.isfinite(tol) or not 0 <= tol < 1:
        raise ValueError("tol must be finite and between zero and one, excluding one")
    a = _real(a)
    if a.ndim != 2 or a.shape[0] != a.shape[1]:
        return None
    layout = _layout(len(a))
    if not layout:
        return None
    scale = np.max(np.abs(a)) or 1.0
    x = a / scale
    norm = np.linalg.norm(x)
    if np.linalg.norm(x - x.T) > 2*tol*norm:
        return None
    basis = _learn(x, *layout)
    # Applying the same pass twice yields Q.T @ x @ Q.
    d = _pass(_pass(x, basis), basis)
    diagonal = d.diagonal().copy()
    np.fill_diagonal(d, 0)
    residual = float(np.linalg.norm(d)/norm) if norm else 0.0
    if not np.isfinite(residual) or residual > tol:
        return None
    with np.errstate(over="raise"):
        diagonal *= scale
    return RotationPlan(basis, diagonal, residual)


def _relabel(diagonal, b, k, change):
    """Express a diagonal in another local basis if the change preserves it."""
    before = b**k
    old = diagonal.reshape(before, b, -1).transpose(0, 2, 1)
    # When columns only change sign or order, preserve exact spectral data.
    perm = np.argmax(np.abs(change), axis=1)
    expected = np.eye(b)[perm]
    eps = 128*np.finfo(np.float64).eps
    if len(set(perm)) == b and np.max(np.abs(np.abs(change)-expected)) <= eps:
        return old[..., perm].transpose(0, 2, 1).ravel()
    # Mixing a degenerate plane or an entire scalar site also works.
    scale = np.max(np.abs(old)) or 1.0
    blocks = (change*(old/scale)[..., None, :]) @ change.T
    new = np.diagonal(blocks, axis1=-2, axis2=-1).copy()
    ix = np.arange(b)
    blocks[..., ix, ix] = 0
    if np.max(np.abs(blocks)) > eps:
        return None
    return (scale*new).transpose(0, 2, 1).ravel()


@dataclass(frozen=True, eq=False)
class RotationPlan:
    """Q diag(d) Q.T in a learned tensor basis, most significant digit first.

    residual is the measured fit error on input plans. Products and powers
    have no source matrix to check and report None. Two separately learned
    plans can compose when local order and sign changes or degeneracies let
    them use the same basis. Otherwise the product raises ValueError.
    """
    basis: tuple
    diagonal: np.ndarray
    residual: Optional[float] = None
    kind = "rotations"

    def __post_init__(self):
        self.diagonal.flags.writeable = False

    @property
    def shape(self):
        n = len(self.diagonal)
        return n, n

    @property
    def slots(self):
        return len(self.diagonal) + sum(q.size for q in self.basis)

    @property
    def T(self):
        return self

    def __getitem__(self, pair):
        i, j = map(index, pair)
        n = len(self.diagonal)
        if not (0 <= i < n and 0 <= j < n):
            raise IndexError("matrix coordinate outside the operator")
        reduced = self.diagonal
        for q in self.basis:
            b = len(q)
            n //= b
            x, i = divmod(i, n)
            y, j = divmod(j, n)
            reduced = (q[x]*q[y]) @ reduced.reshape(b, -1)
        return float(reduced[0])

    def _move(self, x, inverse):
        x = _real(x)
        if x.ndim not in (1, 2) or x.shape[0] != len(self.diagonal):
            raise ValueError("expected an n-vector or n by k array")
        if not x.size:
            return x.copy()
        y = _pass(x, self.basis, inverse)
        return y.ravel() if x.ndim == 1 else y.T

    def to_basis(self, x):
        return self._move(x, False)

    def from_basis(self, x):
        return self._move(x, True)

    def compose(self, other):
        if not isinstance(other, RotationPlan):
            return NotImplemented
        if self.shape != other.shape:
            raise ValueError("matrix sizes differ")
        basis = list(self.basis)
        left, right = self.diagonal, other.diagonal
        with np.errstate(over="raise", invalid="raise"):
            for k, (q, r) in enumerate(zip(self.basis, other.basis)):
                if q is r:
                    continue
                change = q.T @ r
                aligned = _relabel(right, len(q), k, change)
                if aligned is not None:
                    right = aligned
                    continue
                aligned = _relabel(left, len(q), k, change.T)
                if aligned is None:
                    raise ValueError("incompatible rotations, apply the operators successively")
                left, basis[k] = aligned, r
            return RotationPlan(tuple(basis), left*right)

    def __matmul__(self, other):
        if isinstance(other, RotationPlan):
            return self.compose(other)
        y = self.to_basis(other)
        with np.errstate(over="raise", invalid="raise"):
            y *= self.diagonal if y.ndim == 1 else self.diagonal[:, None]
            return self.from_basis(y)

    def __pow__(self, exponent):
        e = index(exponent)
        if e < 0:
            raise ValueError("expected a nonnegative integer power")
        with np.errstate(over="raise", invalid="raise"):
            return RotationPlan(self.basis, self.diagonal**e)
