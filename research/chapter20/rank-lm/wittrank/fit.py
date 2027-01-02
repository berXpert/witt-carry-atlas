"""Fit rectangular blocks plus a low-rank correction in fixed shared coordinates.

The fitted map is Qout @ (block_diag(B) + up @ down) @ Qin.T. Each Q
is an optional small orthogonal mixing matrix tensored with an identity.
See FIT.md for exact completion conditions and a post-hoc accuracy bound.
"""
from dataclasses import dataclass
from itertools import combinations
from operator import index
from typing import Optional

import numpy as np


def _real(a):
    a = np.asarray(a)
    if a.dtype.kind not in "biuf":
        raise ValueError("expected real numeric data")
    if a.dtype.kind in "iu" and a.size and (int(a.max()) > 2**53 or int(a.min()) < -2**53):
        raise ValueError("integer too large for float64")
    x = a.astype(float, copy=False)
    if not np.isfinite(x).all():
        raise ValueError("nonfinite data")
    return x


def _basis(q, n):
    if q is None:
        return None
    q = _real(getattr(q, "q", q)).copy()
    if q.ndim != 2 or not len(q) or q.shape[1] != len(q) or n % len(q):
        raise ValueError("basis must be square and its side divide the axis")
    if np.max(np.abs(q.T @ q - np.eye(len(q)))) > 1e-10:
        raise ValueError("expected an orthogonal basis")
    q.flags.writeable = False
    return q


def _mix(q, a, transpose=False):
    if q is None:
        return a
    return ((q.T if transpose else q) @ a.reshape(len(q), -1)).reshape(a.shape)


def _prepare(matrix, groups, rank, q_in, q_out):
    a = _real(matrix)
    if a.ndim != 2 or not a.size:
        raise ValueError("expected a nonempty matrix")
    m, n = a.shape
    if groups < 1 or m % groups or n % groups or not 0 <= rank <= min(m,n):
        raise ValueError("invalid rank or group count")
    qi = _basis(q_in,n)
    qo = qi if q_in is q_out and m == n else _basis(q_out,m)
    scale = float(np.max(np.abs(a))) or 1.
    x = _mix(qo, a/scale, True)
    x = _mix(qi, x.T, True).T
    return np.ascontiguousarray(x),scale,qi,qo


def _tiles(x, g):
    m,n = x.shape
    return x.reshape(g,m//g,g,n//g).transpose(0,2,1,3)


@dataclass(frozen=True, eq=False)
class Fit:
    blocks: np.ndarray
    up: np.ndarray
    down: np.ndarray
    q_in: Optional[np.ndarray]
    q_out: Optional[np.ndarray]
    history: tuple
    method: str

    @property
    def relative_error(self):
        """Measured relative fit error. Products have no source measurement."""
        return self.history[-1] if self.history else None

    @property
    def parameters(self):
        """Unshared block and factor values, excluding fixed coordinates."""
        return self.blocks.size + self.up.size + self.down.size

    @property
    def slots(self):
        """Parameter count plus coordinate scalars, same object counted once."""
        return self.parameters + sum(a.size for a in
            {id(q):q for q in (self.q_in,self.q_out) if q is not None}.values())

    def dense(self):
        y = self.up @ self.down
        g = len(self.blocks)
        i = np.arange(g)
        _tiles(y,g)[i,i] += self.blocks
        return _mix(self.q_out, _mix(self.q_in,y.T).T)

    def _compose(self,other):
        """Rank costs add. Cross terms are absorbed into one right factor."""
        g,b,c = self.blocks.shape
        if g != len(other.blocks) or c != other.blocks.shape[1]:
            raise ValueError("incompatible block layouts")
        if not np.array_equal(self.q_in,other.q_out):
            raise ValueError("incompatible intermediate coordinates")
        # (D+UV)(B+PQ) = DB + U(VB + (VP)Q) + (DP)Q.
        dp = (self.blocks @ other.up.reshape(g,c,-1)).reshape(g*b,-1)
        vb = self.down.reshape(-1,g,c).transpose(1,0,2) @ other.blocks
        vb = vb.transpose(1,0,2).reshape(self.down.shape[0],other.down.shape[1])
        blocks = self.blocks @ other.blocks
        up = np.hstack((self.up,dp))
        down = np.vstack((vb + (self.down @ other.up) @ other.down, other.down))
        for value in (blocks,up,down):
            if not np.isfinite(value).all():
                raise FloatingPointError("nonfinite product")
            value.flags.writeable = False
        return Fit(blocks,up,down,other.q_in,self.q_out,(),"product")

    def __matmul__(self,x):
        if isinstance(x, Fit):
            return self._compose(x)
        x = _real(x)
        if x.ndim not in (1,2) or len(x) != self.down.shape[1]:
            raise ValueError("expected n-vector or n by k array")
        g,b,c = self.blocks.shape
        a = _mix(self.q_in,x,True).reshape(g,c,-1)
        y = (self.blocks @ a).reshape(g*b,-1)
        if self.up.shape[1]:
            y += self.up @ (self.down @ a.reshape(g*c,-1))
        y = _mix(self.q_out,y)
        return y[:,0] if x.ndim == 1 else y


def _svd(x,r):
    u,s,v = np.linalg.svd(x,full_matrices=False)
    h = np.sqrt(s[:r])
    return u[:,:r]*h, h[:,None]*v[:r]


def _two(x,r):
    # Independent SVDs of the two off-diagonal quadrants. Free diagonal
    # blocks absorb whatever the stacked factors produce on the diagonal.
    m,n = x.shape
    u,v = np.zeros((m,r)),np.zeros((r,n))
    for i,j in ((0,1),(1,0)):
        a,b = _svd(_tiles(x,2)[i,j],r)
        u.reshape(2,m//2,r)[i,:,:a.shape[1]] = a
        v.reshape(r,2,n//2)[:len(b),j,:] = b
    return u,v


def _complete(x,g,r):
    # An off-diagonal witness of rank r identifies one missing diagonal
    # block at a time. Reject ill-conditioned or inconsistent witnesses.
    k = (g-1)//2
    if r > min(k*(len(x)//g),(g-1-k)*(x.shape[1]//g)):
        return None
    tiles = _tiles(x,g)
    result = x.copy()
    for i in range(g):
        order = (i+np.arange(1,g)) % g
        rows,cols = order[:k],order[k:]
        a = tiles[np.ix_(rows,cols)].transpose(0,2,1,3).reshape(k*tiles.shape[2],-1)
        u,s,v = np.linalg.svd(a,full_matrices=False)
        if s[r-1] <= 1e-9*s[0] or (len(s)>r and s[r]>1e-5*s[0]):
            return None
        left = np.hstack(tiles[i,cols]) @ v[:r].T
        right = u[:,:r].T @ np.vstack(tiles[rows,i])
        _tiles(result,g)[i,i] = (left/s[:r]) @ right
    return _svd(result,r)


def fit(matrix, groups, rank, *, q_in=None, q_out=None, max_iter=20,
        tol=1e-10, complete=True):
    """Fit in fixed coordinates. Both axes must be divisible by groups.

    q_in and q_out may be small orthogonal arrays or wittcommon Local
    plans with a .q array. The result's history starts at block-only
    error. Each sweep minimizes over rank-r maps then free blocks. When
    complete=True, use optimal two-group factors or try an exact completion
    for three or more groups before iterating. A numerical fit need not be
    globally optimal. tol applies to relative error or its absolute change.
    """
    g,r,steps = map(index,(groups,rank,max_iter))
    if steps < 1 or not np.isfinite(tol) or tol < 0:
        raise ValueError("expected positive max_iter and nonnegative finite tol")
    x,scale,qi,qo = _prepare(matrix,g,r,q_in,q_out)
    m,n = x.shape
    ids = np.arange(g)
    norm = float(np.linalg.norm(x)) or 1.
    up,down = np.zeros((m,r)),np.zeros((r,n))
    blocks = _tiles(x,g)[ids,ids]
    residual = x.copy()
    _tiles(residual,g)[ids,ids] = 0.
    history = [float(np.linalg.norm(residual)/norm)]
    method = "blocks"

    def accept(u,v,name):
        nonlocal up,down,blocks,method
        y = x - u @ v
        tiles = _tiles(y,g)
        diagonal = tiles[ids,ids]
        tiles[ids,ids] = 0.
        error = float(np.linalg.norm(y)/norm)
        if error > history[-1] or not np.isfinite(error):
            return False
        up,down,blocks,method = u,v,diagonal,name
        history.append(error)
        return True

    if r and history[-1] > tol:
        if complete and g == 2:
            accept(*_two(x,r),"two-corner")
        else:
            if complete and g >= 3:
                candidate = _complete(x,g,r)
                if candidate is not None:
                    accept(*candidate,"completion")
            for _ in range(steps):
                if history[-1] <= tol:
                    break
                _tiles(residual,g)[ids,ids] = _tiles(x,g)[ids,ids] - blocks
                if not accept(*_svd(residual,r),"alternating"):
                    break
                if history[-2]-history[-1] <= tol:
                    break
    with np.errstate(over="raise",invalid="raise"):
        blocks *= scale
        up *= np.sqrt(scale)
        down *= np.sqrt(scale)
    for value in (blocks,up,down):
        value.flags.writeable = False
    return Fit(blocks,up,down,qi,qo,tuple(history),method)


def error_floor(matrix, groups, rank, *, q_in=None, q_out=None):
    """Lower bound in the specified coordinates, up to floating-point error.

    Every wholly off-block rectangle has rank at most rank in the model.
    Combine tail-energy bounds from disjoint row or column strips, and
    from balanced cuts for up to eight groups. Exact for two groups.
    """
    g,r = index(groups),index(rank)
    x,_,_,_ = _prepare(matrix,g,r,q_in,q_out)
    m,n = x.shape
    norm = float(np.linalg.norm(x))
    if not norm or g == 1:
        return 0.
    ir = np.arange(m)//(m//g)
    ic = np.arange(n)//(n//g)

    def tail(rows,cols):
        y = x[np.ix_(rows,cols)]
        if min(y.shape) <= r:
            return 0.
        return np.square(np.linalg.svd(y,compute_uv=False)[r:]).sum()

    lower = max(sum(tail(ir==i,ic!=i) for i in range(g)),
                sum(tail(ir!=i,ic==i) for i in range(g)))
    if 3 <= g <= 8:
        k = g//2
        cuts = []
        for subset in combinations(range(g),k):
            if 2*k == g and subset[0] != 0:
                continue  # A balanced cut and its complement coincide.
            rows,cols = np.isin(ir,subset),np.isin(ic,subset)
            cuts.append(tail(rows,~cols) + tail(~rows,cols))
        fraction = 2*k*(g-k)/(g*(g-1))
        lower = max(lower,max(cuts),np.mean(cuts)/fraction)
    return float(np.sqrt(lower)/norm)


def fit_model(dense, groups, rank, *, basis=None, max_iter=20, return_fits=False):
    """Approximate a LanguageModel in fixed coordinates without retraining.

    groups and rank each take an integer or five module settings. With no basis,
    use the original channel order. A supplied orthogonal array or Local
    plan supplies a shared rotation. Return a new editable model, optionally
    paired with a dictionary of fits in grouped, latent row order.
    """
    from dataclasses import replace
    import torch
    from .model import Attention,LanguageModel

    if not isinstance(dense,LanguageModel):
        raise TypeError("expected a wittrank LanguageModel")
    if isinstance(groups,(int,np.integer)):
        groups = (index(groups),)*5
    groups = tuple(map(index,groups))
    width = dense.config.width
    rotation = None
    if basis is not None:
        if isinstance(basis,torch.Tensor):
            basis = basis.detach().cpu().double().numpy()
        rotation = _real(getattr(basis,"q",basis))
        if (rotation.ndim != 2 or not len(rotation) or
            rotation.shape[1] != len(rotation) or width % len(rotation) or
            np.max(np.abs(rotation.T@rotation-np.eye(len(rotation)))) > 1e-5):
            raise ValueError("expected a compatible orthogonal rotation")
    r = index(rank) if isinstance(rank,(int,np.integer)) else tuple(map(index,rank))
    cfg = replace(dense.config, groups=groups, rank=r,
                  rotation=1 if rotation is None else len(rotation))
    with torch.no_grad(), torch.random.fork_rng(devices=[]):
        source = dense.dense() if max(dense.config.groups)>1 else dense
        target = LanguageModel(cfg).to(source.source_pos)
        for name in ("tokens","norms","readout"):
            getattr(target,name).load_state_dict(getattr(source,name).state_dict())
        for name in ("source_pos","target_pos"):
            getattr(target,name).copy_(getattr(source,name))
        if target.raw is not None:
            target.raw.copy_(torch.tensor(rotation))
            # QR may fix different signs. Use the exact forward convention.
            q = target.rotation().cpu().double().numpy()
        else:
            q = None
        plans = {}
        for k,(src,dst) in enumerate(zip(source.layers,target.layers)):
            if dst.g == 1:
                dst.load_state_dict(src.state_dict())
                continue
            names = ("qkv","out") if isinstance(src,Attention) else ("expand","reduce")
            for j,name in enumerate(names):
                a,b = getattr(src,name),getattr(dst,name)
                w = a.matrix().cpu().double().numpy()
                w = _mix(q,w,True) if j else _mix(q,w.T,True).T
                # Dense rows are (part, group, channel). The NumPy fitter
                # needs contiguous groups, including all three QKV parts.
                w = w.reshape(b.parts,b.g,b.bo,b.i).transpose(1,0,2,3).reshape(-1,b.i)
                p = fit(w,b.g,b.r,max_iter=max_iter)
                plans[f"{k}.{name}"] = p
                b.blocks.copy_(torch.tensor(p.blocks).view_as(b.blocks))
                if b.r:
                    up = p.up.reshape(b.g,b.parts,b.bo,b.r).transpose(1,0,2,3)
                    b.up.copy_(torch.tensor(up.reshape(-1,b.r)))
                    b.down.copy_(torch.tensor(p.down))
                if b.bias is not None:
                    bias = a.bias.cpu().double().numpy()
                    b.bias.copy_(torch.tensor(_mix(q,bias,True) if j else bias))
        target.prepare()
    return (target,plans) if return_fits else target
