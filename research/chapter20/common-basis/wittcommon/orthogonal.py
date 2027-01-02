"""Simultaneous orthogonal block reduction for dense real matrix families.

Every common reducing subspace also reduces a symmetric combination H of
the inputs, and the same holds after adding weighted A.T @ A terms. For H
with simple spectrum, all orthogonal reducing projectors are diagonal in
its eigenbasis. Two eigenvectors must lie on the same side of such a
projector whenever either direction of any input couples them. Thus in
exact arithmetic the connected components give a finest common splitting.

Numerical fits are accepted only after reconstructing *every* input and
checking its relative Frobenius error. A repeated eigenvalue can hide a
finer split. A bounded small-matrix fallback searches for a symmetric
matrix commuting with every input. A failed fit is inconclusive.
"""
from dataclasses import dataclass
from itertools import groupby
from operator import index

import numpy as np


def _input(a, n=None):
    a = np.asarray(a)
    if a.ndim != 2 or a.shape[0] == 0 or a.shape[0] != a.shape[1]:
        raise ValueError("expected nonempty square matrices")
    if n is not None and len(a) != n:
        raise ValueError("matrix sizes differ")
    if a.dtype.kind not in "biuf":
        raise TypeError("expected real numeric matrices")
    if a.dtype.kind in "iu" and (int(a.max()) > 2**53 or int(a.min()) < -2**53):
        raise ValueError("integer too large for float64")
    a = a.astype(np.float64, copy=False)
    if not np.isfinite(a).all():
        raise ValueError("nonfinite matrix")
    # Scale first so that even disparate input magnitudes are safe to square.
    scale = np.abs(a).max() or 1.0
    x = a / scale
    return x, scale, np.linalg.norm(x) or 1.0


def _splitter(inputs, rng, gram):
    h = np.zeros_like(inputs[0][0])
    for a, _, norm in inputs:
        h += (rng.normal() / (2*norm)) * (a + a.T)
        if gram:
            h += (rng.normal() / norm**2) * (a.T @ a)
    values, q = np.linalg.eigh(h)
    # A skew family may leave only roundoff in the first combination.
    cutoff = 32 * len(h) * np.finfo(float).eps * max(1.0, np.abs(values).max())
    return q, bool(np.any(np.diff(values) <= cutoff))


def _commutant(inputs, rng):
    """Generic symmetric solution of XA=AX, bounded to small repeated cases."""
    n = len(inputs[0][0])
    k = n*(n+1)//2
    if n > 16 or len(inputs)*n*n*k > 4_000_000:
        return None
    i, j = np.triu_indices(n)
    units = np.zeros((k,n,n))
    units[np.arange(k),i,j] = units[np.arange(k),j,i] = 1
    constraints = np.empty((len(inputs), k, n*n))
    for row, (a, _, norm) in zip(constraints, inputs):
        row[:] = ((units @ a - a @ units) / norm).reshape(k, -1)
    system = constraints.transpose(0,2,1).reshape(-1,k)
    _, s, vh = np.linalg.svd(system, full_matrices=False)
    null = vh[s <= np.finfo(float).eps * max(system.shape) * s[0]]
    if len(null) < 2:  # The scalar identity alone cannot split the space.
        return None
    coeff = rng.normal(size=len(null)) @ null
    h = np.einsum("i,ijk->jk", coeff, units)
    return np.linalg.eigh(h)[1]


def _components(coupling, cutoff):
    graph = coupling > cutoff
    graph = graph | graph.T
    n = len(graph)
    unseen = np.ones(n, dtype=bool)
    components = []
    for start in range(n):
        if not unseen[start]:
            continue
        unseen[start] = False
        nodes = [start]
        for current in nodes:  # List iterator visits the newly added neighbors.
            new = np.flatnonzero(graph[current] & unseen)
            unseen[new] = False
            nodes.extend(new.tolist())
            if len(nodes) == n:
                return []
        components.append(nodes)
    return sorted(components, key=len)


def _verify(inputs, q, transformed, components, tol, method):
    # Pack equal widths together. The two leading axes are matrix and block.
    blocks = []
    groups = [np.asarray(list(g)) for _, g in groupby(components, key=len)]
    for ids in groups:
        batch = []
        for d, (_, scale, _) in zip(transformed, inputs):
            with np.errstate(over="ignore"):
                block = d[ids[:,:,None], ids[:,None,:]] * scale
            if not np.isfinite(block).all():
                return None
            batch.append(block)
        block = np.stack(batch)
        block.flags.writeable = False
        blocks.append(block)

    errors = []
    for j, (a, scale, norm) in enumerate(inputs):
        approx = np.zeros_like(a)
        for ids, group in zip(groups, blocks):
            approx[ids[:,:,None], ids[:,None,:]] = group[j] / scale
        error = float(np.linalg.norm(q @ approx @ q.T - a) / norm)
        if not np.isfinite(error) or error > tol:
            return None
        errors.append(error)
    basis = q[:,np.concatenate(components)]
    basis.flags.writeable = False
    widths = tuple(map(len, components))
    return Orthogonal(basis, tuple(blocks), widths, tuple(errors), method)


def _reduce(inputs, q, tol, method):
    transformed = []
    coupling = np.zeros_like(q)
    for a, _, norm in inputs:
        d = q.T @ a @ q
        transformed.append(d)
        np.maximum(coupling, np.abs(d) / norm, out=coupling)
    # First allow localized roundoff near close eigenvalues. If the aggregate
    # error is too high, use a tighter threshold for all n**2 coefficients.
    for cutoff in (tol, tol / len(q)):
        components = _components(coupling, cutoff)
        if not components:
            return None
        plan = _verify(inputs, q, transformed, components, tol, method)
        if plan is not None:
            return plan
    return None


def discover(matrices, *, tol=1e-10, seed=35):
    """Find at least two common blocks for two or more real square matrices.

    The dense fit needs O(m*n**3) work for m matrices of side n, plus an
    optional bounded SVD when eigenvalues repeat. A plan keeps one dense Q.
    Its per-input residual is ||A - Q B Q.T||_F / ||A||_F, zero on zero.
    Return None if the search finds no verified nontrivial split.
    """
    tol = float(tol)
    if not 0 <= tol < 1:
        raise ValueError("tol must be in [0,1)")
    inputs = []
    for a in matrices:
        inputs.append(_input(a, len(inputs[0][0]) if inputs else None))
    if len(inputs) < 2:
        raise ValueError("need at least two matrices")
    n = len(inputs[0][0])
    if n < 2:
        return None
    rng = np.random.default_rng(seed)
    candidates = []
    for gram, label in ((False, "symmetric"), (True, "gram")):
        q, repeated = _splitter(inputs, rng, gram)
        plan = _reduce(inputs, q, tol, label)
        if plan is not None:
            candidates.append(plan)
        if not repeated or (plan is not None and len(plan.widths) == n):
            break
    else:
        q = _commutant(inputs, rng)
        if q is not None:
            plan = _reduce(inputs, q, tol, "commutant")
            if plan is not None:
                candidates.append(plan)
    return min(candidates, key=lambda p: p.slots, default=None)


@dataclass(frozen=True, eq=False)
class Orthogonal:
    """A shared Q and groups of blocks packed by width, smallest first.

    For a group of width w, blocks[g] has shape (members, count, w, w).
    In transformed coordinates a vector is a head-to-tail list of blocks.
    A composed plan has one member and no measured source residual.
    """
    basis: np.ndarray
    blocks: tuple
    widths: tuple
    residuals: tuple
    method: str
    kind = "orthogonal"

    @property
    def shape(self):
        return self.basis.shape

    @property
    def slots(self):
        return self.basis.size + sum(b.size for b in self.blocks)

    def _vector(self, x):
        x = np.asarray(x)
        if x.ndim not in (1,2) or len(x) != len(self.basis):
            raise ValueError("expected an n-vector or n by k array")
        if x.dtype.kind not in "biufc" or not np.isfinite(x).all():
            raise ValueError("expected finite numeric entries")
        return x.astype(complex if np.iscomplexobj(x) else float, copy=False)

    def _indices(self, indices):
        ids = tuple(map(index, indices))
        if any(i < 0 or i >= len(self.residuals) for i in ids):
            raise IndexError("matrix index out of bounds")
        return ids

    def to_basis(self, x):
        return self.basis.T @ self._vector(x)

    def from_basis(self, x):
        return self.basis @ self._vector(x)

    def _run(self, ids, x):
        out = np.empty_like(x)
        start = 0
        cols = 1 if x.ndim == 1 else x.shape[1]
        for group in self.blocks:
            _, count, width, _ = group.shape
            end = start + count * width
            y = x[start:end].reshape(count, width, cols)
            for i in reversed(ids):
                y = group[i] @ y
            out[start:end] = y.reshape(out[start:end].shape)
            start = end
        return out

    def product_basis(self, indices, x):
        """Apply a written-order product directly in the shared coordinates."""
        return self._run(self._indices(indices), self._vector(x))

    def apply_basis(self, index, x):
        return self.product_basis((index,), x)

    def product(self, indices, x):
        """Compute A[i] @ A[j] @ x for indices [i, j] with two basis changes."""
        ids = self._indices(indices)
        if not ids:
            return self._vector(x).copy()
        return self.basis @ self._run(ids, self.to_basis(x))

    def apply(self, index, x):
        return self.product((index,), x)

    def extend(self, matrices, *, tol=1e-10):
        """Append new members only if they verify in these exact coordinates.

        The original plan is unchanged. A mismatch returns None. The residual
        budget applies to each newly added matrix independently.
        """
        tol = float(tol)
        if not 0 <= tol < 1:
            raise ValueError("tol must be in [0,1)")
        q = self.basis
        inputs = [_input(a, len(q)) for a in matrices]
        if not inputs:
            return self
        ends = np.cumsum(self.widths)
        components = [np.arange(e-w, e) for w, e in zip(self.widths, ends)]
        extra = _verify(inputs, q, [q.T @ a @ q for a, _, _ in inputs],
                        components, tol, self.method)
        if extra is None:
            return None
        blocks = tuple(np.concatenate((old, new)) for old, new in
                       zip(self.blocks, extra.blocks))
        for group in blocks:
            group.flags.writeable = False
        return Orthogonal(q, blocks, self.widths, self.residuals + extra.residuals,
                          self.method)

    def compose(self, indices):
        """Return a one-member plan with a precomputed written-order product."""
        ids = self._indices(indices)
        packed = []
        for group in self.blocks:
            if ids:
                value = group[ids[0]]
                for i in ids[1:]:
                    value = value @ group[i]
            else:
                value = np.broadcast_to(np.eye(group.shape[-1]), group.shape[1:])
            if not np.isfinite(value).all():
                raise FloatingPointError("nonfinite product")
            value = value[None]
            value.flags.writeable = False
            packed.append(value)
        return Orthogonal(self.basis, tuple(packed), self.widths, (None,), "product")

    def __matmul__(self, x):
        if len(self.residuals) != 1:
            raise TypeError("choose a member with apply or a product with compose")
        return self.apply(0, x)

    def unit_sequence(self,count,*,cutoff=None):
        """Yield predictions A (A^+ B)^t in the frozen block coordinates.

        Assumes two inputs A, B=A P, where P is orthogonal, A is symmetric
        and A P=P.T A (e.g. Chapter 20 unit partners). The input pair alone
        does not certify the law or the labels of unseen matrices.
        """
        count = index(count)
        if count < 0 or len(self.residuals) != 2:
            raise ValueError("expected two inputs and a nonnegative prediction count")
        if cutoff is None:
            norm = np.sqrt(sum(np.square(group[0]).sum() for group in self.blocks))
            cutoff = self.shape[0]*np.finfo(float).eps*norm
        if not np.isfinite(cutoff) or cutoff < 0:
            raise ValueError("invalid pseudoinverse cutoff")
        transfers = []
        current = []
        for a,b in self.blocks:
            if not np.allclose(a,a.swapaxes(1,2),rtol=1e-9,atol=cutoff):
                raise ValueError("the first operator must be symmetric")
            values,q = np.linalg.eigh(a)
            inv = np.zeros_like(values)
            np.divide(1.,values,out=inv,where=np.abs(values)>cutoff)
            pinv = (q*inv[:,None,:]) @ q.swapaxes(-1,-2)
            transfers.append(pinv @ b)
            current.append(a)
        for step in range(count):
            if step:
                current = [c @ t for c,t in zip(current,transfers)]
            for group in current:
                if not np.isfinite(group).all():
                    raise FloatingPointError("nonfinite recurrence")
                group.flags.writeable = False
            yield Orthogonal(self.basis,tuple(c[None] for c in current),
                             self.widths,(None,),"unit-prediction")
