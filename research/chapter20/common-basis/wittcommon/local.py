"""Discover coordinates Q (x) I for a family of noncommuting operators."""
from dataclasses import dataclass
from operator import index

import numpy as np


def _arrays(matrices):
    items = tuple(np.asarray(a) for a in matrices)
    if len(items) < 2:
        raise ValueError("provide at least two matrices")
    n = items[0].shape[0] if items[0].ndim == 2 else 0
    if n < 2 or any(a.shape != (n,n) for a in items):
        raise ValueError("expected square matrices of equal side >= 2")
    for a in items:
        if a.dtype.kind not in "biuf" or not np.isfinite(a).all():
            raise ValueError("expected finite real matrices")
        if a.dtype.kind in "iu" and (int(a.max()) > 2**53 or int(a.min()) < -2**53):
            raise ValueError("integer outside exact float64 range")
    return tuple(a.astype(float,copy=False) for a in items)


def _sizes(n,limit):
    return [g for g in range(min(n,index(limit)),1,-1) if n % g == 0]


def _norm(x):
    return np.sqrt(np.sum(x*x))


def lower_bounds(matrices, *, max_groups=32):
    """Relative Frobenius lower bounds per member by partial transpose."""
    items = _arrays(matrices)
    n = len(items[0])
    bounds = {}
    for g in _sizes(n,max_groups):
        b = n//g
        values = []
        for a in items:
            x = (a/(np.max(np.abs(a)) or 1.)).reshape(g,b,g,b)
            values.append(float(_norm(x-x.transpose(2,1,0,3))/(2*(_norm(x) or 1.))))
        bounds[g] = tuple(values)
    return bounds


def _coord(x,g,b):
    x = np.asarray(x)
    if x.ndim not in (1,2) or x.shape[0] != g*b or x.dtype.kind not in "biufc":
        raise ValueError("expected numeric n-vector or n by k array")
    return x.reshape(g,b,1 if x.ndim == 1 else x.shape[1]), x.shape


def _id(i,n):
    i = index(i)
    if not 0 <= i < n:
        raise IndexError("operator index out of range")
    return i


@dataclass(frozen=True, eq=False)
class BlockProduct:
    q: np.ndarray
    blocks: np.ndarray

    def __matmul__(self,x):
        g,b,_ = self.blocks.shape
        a, shape = _coord(x,g,b)
        t = (self.q.T @ a.reshape(g,-1)).reshape(a.shape)
        return (self.q @ (self.blocks @ t).reshape(g,-1)).reshape(shape)

    def to_dense(self):
        return self @ np.eye(len(self.q)*self.blocks.shape[1])


@dataclass(frozen=True, eq=False)
class Local:
    """Column-vector convention. Indices are in written order."""
    q: np.ndarray
    blocks: np.ndarray
    residuals: tuple
    kind = "local"

    @property
    def widths(self):
        return (self.blocks.shape[2],)*len(self.q)

    @property
    def slots(self):
        return self.q.size + self.blocks.size

    def _move(self,x,q):
        a, shape = _coord(x,len(q),self.blocks.shape[2])
        return (q @ a.reshape(len(q),-1)).reshape(shape)

    def to_basis(self,x):
        return self._move(x,self.q.T)

    def from_basis(self,x):
        return self._move(x,self.q)

    def apply_basis(self,i,x):
        a, shape = _coord(x,len(self.q),self.blocks.shape[2])
        return (self.blocks[_id(i,len(self.blocks))] @ a).reshape(shape)

    def apply(self,i,x):
        return self.product((i,),x)

    def product(self,indices,x):
        ids = tuple(_id(i,len(self.blocks)) for i in indices)
        g,b = len(self.q),self.blocks.shape[2]
        a, shape = _coord(x,g,b)
        y = (self.q.T @ a.reshape(g,-1)).reshape(a.shape)
        for i in reversed(ids):
            y = self.blocks[i] @ y
        return (self.q @ y.reshape(g,-1)).reshape(shape)

    def compose(self,indices):
        ids = tuple(_id(i,len(self.blocks)) for i in indices)
        if not ids:
            y = np.broadcast_to(np.eye(self.blocks.shape[-1]),self.blocks.shape[1:])
        else:
            y = self.blocks[ids[0]]
            for i in ids[1:]:
                y = y @ self.blocks[i]
        y.flags.writeable = False
        return BlockProduct(self.q,y)


def _fit(items,scales,g,tol,rng):
    n = len(items[0])
    b = n//g
    # Each g by g slice is Q diag(B[:,r,s]) Q.T. Mix all members to
    # resolve joint signatures even when individual blocks repeat.
    mix = np.zeros((g,g))
    for a,scale in zip(items,scales):
        x = (a/scale).reshape(g,b,g,b)
        mix += np.einsum("irjs,rs->ij",x,rng.standard_normal((b,b)))
    q = np.linalg.eigh(mix+mix.T)[1]
    ids = np.arange(g)
    blocks, residuals = [], []
    for a,scale in zip(items,scales):
        x = a / scale
        left = (q.T @ x.reshape(g,-1)).reshape(n,g,b)
        transformed = (q.T @ left).reshape(g,b,g,b)
        diag = transformed[ids,:,ids,:]
        transformed[ids,:,ids,:] = 0
        err = float(_norm(transformed)/(_norm(x) or 1.))
        if not np.isfinite(err) or err > tol:
            return None
        with np.errstate(over="raise",invalid="raise"):
            blocks.append(diag*scale)
        residuals.append(err)
    packed = np.stack(blocks)
    q.flags.writeable = packed.flags.writeable = False
    return Local(q,packed,tuple(residuals))


def discover(matrices, *, tol=1e-10, max_groups=32, seed=35, trials=2, block_multiple=1):
    """Try equal blocks, most groups first, checking every matrix and entry."""
    if not 0 <= tol < 1 or index(trials) < 1 or index(max_groups) < 2:
        raise ValueError("invalid search limits")
    if index(block_multiple) < 1:
        raise ValueError("block_multiple must be positive")
    items = _arrays(matrices)
    n = len(items[0])
    scales = tuple(float(np.max(np.abs(a))) or 1. for a in items)
    rng = np.random.default_rng(seed)
    for g in _sizes(n,max_groups):
        b = n//g
        if b % block_multiple:
            continue
        # The skew fraction on just the first member can rule out the model.
        x = (items[0]/scales[0]).reshape(g,b,g,b)
        if _norm(x-x.transpose(2,1,0,3)) > 2*tol*_norm(x):
            continue
        for _ in range(trials):
            result = _fit(items,scales,g,tol,rng)
            if result is not None:
                return result
    return None
