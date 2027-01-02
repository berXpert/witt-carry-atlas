"""Closed tree arithmetic and optional blockwise rank reduction."""
from dataclasses import dataclass
from operator import index
import math

import torch
from witttree import levels
from .tree import Tree, snapshot, _block_apply, _input, _native, _swap


def _matched(left,right):
    a = snapshot(left)
    b = a if right is left else snapshot(right)
    if a.width!=b.width or a.leaves.dtype!=b.leaves.dtype:
        raise ValueError("operators need the same width and precision")
    return a,b


def _positions(src,dst):
    inv = torch.empty_like(src)
    inv[src] = torch.arange(len(src))
    return inv[dst]


def _align(a,b):
    """Move b to a's coordinates, allowing subtree swaps and leaf permutations."""
    if a.leaves.shape!=b.leaves.shape:
        raise ValueError("incompatible leaves, use compose")
    if torch.equal(a.order,b.order):
        return b
    ids = _positions(b.order,a.order)
    n = len(ids)
    g,s,_ = a.leaves.shape
    for h in levels(g):
        parts = ids.reshape(h,-1)//(n//h)
        if not (parts==parts[:,:1]).all():
            raise ValueError("incompatible partitions, use compose")
    rows = ids.reshape(g,s)%s
    leaves = b.leaves[parts[:,0,None,None],rows[:,:,None],rows[:,None,:]]
    edges = {}
    for h,(u,v) in b.edges.items():
        def permute(z):
            return z.reshape(n,-1)[ids].reshape_as(z)
        p = permute(u)
        edges[h] = p,p if u is v else permute(v)
    return Tree(leaves,edges,a.order)


@dataclass(frozen=True)
class Composition:
    """Lazy AB. Apply directly in internal coordinates, with one optional gather."""
    left: Tree
    right: Tree
    middle: object

    def __call__(self,x):
        a,b = self.left,self.right
        z = _input(x,b.order,b.leaves.dtype).T
        y = _block_apply(b.leaves,b.edges,z)
        if self.middle is not None:
            y = y.index_select(0,self.middle)
        out = _block_apply(a.leaves,a.edges,y)
        return _native(out.T,a.order,x.shape)


def compose(left,right):
    """Lazy product AB, including unrelated binary partitions."""
    a,b = _matched(left,right)
    gather = None if torch.equal(a.order,b.order) else _positions(b.order,a.order)
    return Composition(a,b,gather)


def _assemble(leaves,order,off,diagonal):
    """Distribute low-rank diagonal updates to every finer disjoint block.

    Once attached to a label, each factor restricts to descendants by reshape.
    Factors inherited from ancestors are views, never expanded dense updates.
    """
    n = len(order)
    g,b,_ = leaves.shape
    carry = []
    edges = {}
    for h in levels(g):
        factors = off.get(h,[])+carry
        if factors:
            edges[h] = tuple(torch.cat([pair[j].reshape(h,n//h,-1) for pair in factors],dim=2)
                             for j in (0,1))
        if h in diagonal:
            carry.append(diagonal[h])
    for u,v in carry:
        leaves.add_(u.reshape(g,b,-1) @ v.reshape(g,b,-1).mT)
    return Tree(leaves,edges,order)


@torch.no_grad()
def multiply(left,right):
    """Compile AB to a new tree, untruncated. Requires matching partitions.

    Rank may grow with depth. Use compose for a lazy product or compress
    afterwards if a blockwise approximation is acceptable.
    """
    from .local import block_product
    return block_product(left,right).as_tree()


@torch.no_grad()
def inverse(model,*,shift=0.,dtype=None):
    """Compile the inverse into an ordinary tree. Prefer factorize for solves."""
    from .factor import Factorization, factorize
    if isinstance(model,Factorization):
        if shift or dtype is not None:
            raise ValueError("set shift and dtype at factorization time")
        f = model
    else:
        f = factorize(model,shift=shift,dtype=dtype)
    off,diagonal = {},{}
    for h,w,z,cores in _inverse_terms(f):
        ids = torch.arange(h)
        other = cores[ids,:,1-ids%2,:]
        own = cores[ids,:,ids%2,:]
        off[h] = [(-(w @ other),z)]
        diagonal[h] = -(w @ own),z
    return _assemble(f.leaf_inverse.clone(),f.order,off,diagonal)


def _inverse_terms(f):
    from .factor import _update
    g,b,_ = f.leaf_inverse.shape
    n = g*b
    for i,(w,v,core) in enumerate(f.stages):
        h,s,r = w.shape
        z = v.reshape(n,r)
        # Apply the transposed child inverse to V, reversing the stages.
        for p,q,c in reversed(f.stages[:i]):
            z = _update(z,q,p,c.mT)
        z = (f.leaf_inverse.mT @ z.reshape(g,b,r)).reshape(h,s,r)
        cores = core.reshape(h,r,2,r)
        yield h,w,z,cores


@torch.no_grad()
def inverse_diagonal(f):
    """Return diag(A^-1) from a reusable factorization without n solves."""
    d = f.leaf_inverse.diagonal(dim1=1,dim2=2).flatten().clone()
    for h,w,z,cores in _inverse_terms(f):
        ids = torch.arange(h)
        own = cores[ids,:,ids%2,:]
        d.sub_(((w @ own)*z).sum(-1).flatten())
    return _native(d,f.order,d.shape)


@dataclass(frozen=True)
class Compression:
    original_ranks: dict
    ranks: dict
    frobenius_norm: float
    discarded_norm: float

    @property
    def relative_error(self):
        return self.discarded_norm/self.frobenius_norm if self.frobenius_norm else 0.


@torch.no_grad()
def compress(model,*,max_rank=None,rtol=0.):
    """QR + small SVD on each disjoint block, retaining one rank per level.

    Choose the smallest shared rank so every sibling block meets its relative
    Frobenius tolerance, then enforce an optional hard cap. The cap can
    override the tolerance. Reported discarded energy excludes roundoff.
    """
    a = snapshot(model)
    cap = None if max_rank is None else index(max_rank)
    if not 0<=rtol<1 or (cap is not None and cap<0):
        raise ValueError("need 0<=rtol<1 and nonnegative rank cap")
    total = a.leaves.double().square().sum().item()
    omitted = 0.
    edges = {}
    for h,(u,v) in a.edges.items():
        qu,ru = torch.linalg.qr(u)
        qv,rv = torch.linalg.qr(v)
        left,d,right = torch.linalg.svd(ru @ _swap(rv).mT,full_matrices=False)
        energy = d.double().square()
        total += energy.sum().item()
        tail = energy.flip(1).cumsum(1).flip(1)
        r = int((tail>rtol**2*tail[:,:1]).sum(1).max())
        if cap is not None:
            r = min(r,cap)
        omitted += energy[:,r:].sum().item()
        if r:
            root = d[:,:r].sqrt()[:,None,:]
            edges[h] = (qu @ (left[:,:,:r]*root),qv @ _swap(right.mT[:,:,:r]*root))
    out = Tree(a.leaves,edges,a.order)
    return out,Compression(a.ranks,out.ranks,math.sqrt(total),math.sqrt(omitted))
